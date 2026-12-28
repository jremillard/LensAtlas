# Infrared lens, 3 elements, 3.5 mm, f/2.87

- lens: US11360290B2/embodiment-2
- source: US11360290B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: infrared lens
- elements: 3
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.5
- f_number: 2.87
- half_field_deg: 7.7
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, projection apparatus,
detecting module and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 3.5 mm at f/2.87, with a half field of 7.7 degrees.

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
- Half field: 7.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.213 | air | stop |
| 2 | 0.835 | 1.1 | 1.536 / 56.1 | element 1, asphere |
| 3 | -191.902 | 0.099 | air | asphere |
| 4 | 2.233 | 0.235 | 1.641 / 19.4 | element 2, asphere |
| 5 | 0.41 | 0.728 | air | asphere |
| 6 | -70.929 | 0.682 | 1.535 / 56 | element 3, asphere |
| 7 | -0.824 | 0.446 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.16115 | 4.3466E-03 | 1.2356E-02 | 0 |
| 3 | -44.051 | 1.1178E-01 | -2.4026E-01 | -4.6191E+00 |
| 4 | 17.967 | -2.3657E+00 | 7.8056E-01 | -1.2957E+01 |
| 5 | -0.95644 | -1.6325E+00 | 5.125E+00 | 0 |
| 6 | -79.201 | -7.9869E-02 | -7.281E-02 | 0 |
| 7 | -0.2103 | 1.4107E-02 | 1.0737E-02 | -1.9248E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.55 | mm | 0.0124 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -0.82 | mm | 0.00656 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.55 | mm | 0.0124 | printed | TABLE-US-00003 or the text next to it |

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
