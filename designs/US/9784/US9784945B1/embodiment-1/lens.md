# Infrared lens, 4 elements, 1.72 mm, f/2.45

- lens: US9784945B1/embodiment-1
- source: US9784945B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.72
- f_number: 2.45
- half_field_deg: 55.2
- wavelength_um: 0.855
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 1.72 mm at f/2.45, with a half field of 55.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.855 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.189 | 0.292 | 1.537 / 55.9 | element 1, asphere |
| 2 | 1.567 | 0.947 | air | asphere |
| 3 | infinity | -0.002 | air | stop |
| 4 | 1.882 | 1.017 | 1.537 / 55.9 | element 2, asphere |
| 5 | -1.585 | 0.354 | air | asphere |
| 6 | -1.915 | 0.279 | 1.527 / 55.7 | element 3, asphere |
| 7 | -1.697 | 0.199 | air | asphere |
| 8 | 1.308 | 0.382 | 1.619 / 23.3 | element 4, asphere |
| 9 | 1.193 | 0.35 | air | asphere |
| 10 | infinity | 0.7 | 1.51 / 64.2 |  |
| 11 | infinity | 0.482 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 14.719 | 2.7111E-01 | -2.848E-01 | 2.4065E-01 | -1.4643E-01 | 4.9588E-02 | -7.0754E-03 |
| 2 | -1.6404 | 4.6264E-01 | -2.3377E-02 | -4.5955E-01 | 1.5346E+00 | -1.6211E+00 | 4.8411E-01 |
| 4 | -35.473 | 6.0916E-01 | -2.5901E+00 | 8.6677E+00 | -1.885E+01 | 1.6183E+01 | 3.234E+00 |
| 5 | 1.1243 | 8.1047E-02 | -2.6262E-01 | 2.8416E-01 | -2.8017E-01 | 1.7362E-02 | 7.4138E-02 |
| 6 | -0.64575 | 4.3119E-01 | -1.5086E+00 | 2.8732E+00 | -5.0596E+00 | 5.3801E+00 | -2.2292E+00 |
| 7 | -1.1913 | 1.5543E-01 | -6.8252E-01 | 1.5848E+00 | -2.8378E+00 | 2.9997E+00 | -1.1349E+00 |
| 8 | -0.71413 | -4.311E-01 | 1.2671E-01 | -6.9714E-02 | 9.6156E-02 | -5.1282E-02 | 9.0196E-03 |
| 9 | -0.64166 | -3.7721E-01 | 1.1708E-01 | -3.3571E-03 | -2.7787E-02 | 1.2778E-02 | -2.1047E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.72 | mm | 0.00688 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.03 | mm | 0.0242 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.79 | mm | 0.0143 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.6 | mm | 0.157 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 82.12 | mm | 0.657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element4` (calculated 81.1838): weak meniscus (R 1.308/1.193); table gives
  81.18, printed 82.12, within radius rounding.
