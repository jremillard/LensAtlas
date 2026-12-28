# Infrared lens, 3 elements, 3.49 mm, f/2.91

- lens: US11360290B2/embodiment-3
- source: US11360290B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: infrared lens
- elements: 3
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.49
- f_number: 2.91
- half_field_deg: 8.1
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, projection apparatus,
detecting module and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 3.49 mm at f/2.91, with a half field of 8.1 degrees.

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
| 1 | infinity | -0.219 | air | stop |
| 2 | 0.832 | 1.1 | 1.536 / 56.1 | element 1, asphere |
| 3 | 12.122 | 0.078 | air | asphere |
| 4 | 1.826 | 0.235 | 1.634 / 20.4 | element 2, asphere |
| 5 | 0.425 | 0.803 | air | asphere |
| 6 | -8.118 | 0.65 | 1.634 / 20.4 | element 3, asphere |
| 7 | -0.94 | 0.405 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.14363 | 1.6236E-03 | 1.0931E-02 | 0 |
| 3 | -99 | -1.0885E-03 | 2.5879E-01 | -8.1284E+00 |
| 4 | 11.524 | -2.2956E+00 | 2.3824E-01 | -1.6394E+01 |
| 5 | -0.84375 | -1.5125E+00 | 3.2494E+00 | 0 |
| 6 | -99 | -5.9733E-02 | 7.0589E-02 | 0 |
| 7 | -0.23646 | -5.0579E-03 | 2.2086E-02 | -9.4838E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.49 | mm | 0.014 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.61 | mm | 0.0129 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -0.93 | mm | 0.00744 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.62 | mm | 0.013 | printed | TABLE-US-00006 or the text next to it |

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
