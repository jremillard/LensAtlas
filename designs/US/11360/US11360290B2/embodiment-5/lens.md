# Infrared lens, 3 elements, 3.49 mm, f/2.63

- lens: US11360290B2/embodiment-5
- source: US11360290B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: infrared lens
- elements: 3
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.49
- f_number: 2.63
- half_field_deg: 8.1
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, projection apparatus,
detecting module and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 3.49 mm at f/2.63, with a half field of 8.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.226 | air | stop |
| 2 | 1.052 | 1.1 | 1.641 / 19.4 | element 1, asphere |
| 3 | -45.249 | 0.03 | air | asphere |
| 4 | 1.052 | 0.255 | 1.641 / 19.4 | element 2, asphere |
| 5 | 0.398 | 0.949 | air | asphere |
| 6 | -2.826 | 0.666 | 1.641 / 19.4 | element 3, asphere |
| 7 | -0.909 | 0.2 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.5171 | 4.0589E-02 | 3.104E-02 | 0 | 0 |
| 3 | -99 | 1.7467E-01 | -5.968E-01 | -2.4896E+00 | 7.0244E+00 |
| 4 | 2.6576 | -1.1084E+00 | -8.1632E-01 | -9.8414E+00 | 1.4417E+01 |
| 5 | -0.25492 | -1.6941E+00 | -1.2505E+00 | -2.1087E+01 | 0 |
| 6 | 7.8147 | -1.5488E-01 | -3.3582E-01 | 0 | 0 |
| 7 | -0.5256 | -8.4249E-02 | -1.3833E-01 | -8.5337E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.49 | mm | 0.014 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.62 | mm | 0.013 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.18 | mm | 0.00944 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.84 | mm | 0.0147 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms,
  wavelength.
