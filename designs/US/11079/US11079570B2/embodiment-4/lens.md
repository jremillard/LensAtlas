# Infrared lens, 4 elements, 3.58 mm, f/1.1

- lens: US11079570B2/embodiment-4
- source: US11079570B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.58
- f_number: 1.1
- half_field_deg: 23
- wavelength_um: 1.33
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly
and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length is 3.58 mm at
f/1.1, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 1.33 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 20000 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.275 | 0.313 | 1.633 / 19.4 | element 1, asphere |
| 2 | 0.892 | 0.315 | air | asphere |
| 3 | infinity | -0.041 | air | stop |
| 4 | 1.406 | 1.211 | 1.61 / 23.5 | element 2, asphere |
| 5 | -18.061 | 0.306 | air | asphere |
| 6 | infinity | 0.528 | air |  |
| 7 | -1.028 | 0.422 | 1.633 / 19.4 | element 3, asphere |
| 8 | -0.842 | 0.03 | air | asphere |
| 9 | 1.588 | 0.286 | 1.633 / 19.4 | element 4, asphere |
| 10 | 0.902 | 0.7 | air | asphere |
| 11 | infinity | 0.21 | 1.504 / 64.2 |  |
| 12 | infinity | 0.621 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.4548 | 9.6083E-02 | -1.6667E-01 | 1.2257E-01 | -5.5111E-02 | 1.2588E-02 | -1.0993E-03 | 0 |
| 2 | -2.1238 | -1.2888E-01 | 8.5108E-02 | -8.3258E-02 | 3.9883E-02 | -9.2674E-03 | 8.8252E-04 | 0 |
| 4 | -0.51219 | -9.6801E-02 | 5.4024E-02 | -5.295E-02 | 2.174E-02 | -4.2976E-03 | 3.0401E-04 | 0 |
| 5 | -90 | -1.8718E-02 | 1.3301E-02 | -1.8825E-02 | 7.7786E-03 | -1.3706E-03 | 8.0124E-05 | 0 |
| 7 | -3.165 | -3.1484E-02 | -5.9992E-02 | 1.7705E-01 | -1.3648E-01 | 5.2852E-02 | -1.0392E-02 | 8.542E-04 |
| 8 | -3.5046 | 1.8164E-01 | -7.5467E-01 | 1.4506E+00 | -1.535E+00 | 9.6746E-01 | -3.356E-01 | 4.9445E-02 |
| 9 | -4.8296 | 7.5945E-02 | -3.2362E-01 | 3.865E-01 | -2.8285E-01 | 1.0092E-01 | -9.4699E-03 | -2.4286E-03 |
| 10 | -13.25 | 3.2539E-01 | -9.1368E-01 | 1.3004E+00 | -1.1748E+00 | 6.3462E-01 | -1.8669E-01 | 2.2894E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.58 | mm | 0.0143 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.88 | mm | 0.055 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.19 | mm | 0.0175 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.92 | mm | 0.0314 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.94 | mm | 0.0315 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
