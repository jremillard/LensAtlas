# Infrared lens, 3 elements, 3.5 mm, f/2.87

- lens: US11360290B2/embodiment-6
- source: US11360290B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: infrared lens
- elements: 3
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.5
- f_number: 2.87
- half_field_deg: 8.1
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, projection apparatus,
detecting module and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 3.5 mm at f/2.87, with a half field of 8.1 degrees.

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
| 1 | infinity | -0.221 | air | stop |
| 2 | 0.815 | 1.092 | 1.536 / 56.1 | element 1, asphere |
| 3 | 2.516 | 0.124 | air | asphere |
| 4 | 1.682 | 0.235 | 1.617 / 23.5 | element 2, asphere |
| 5 | 0.428 | 0.798 | air | asphere |
| 6 | -42.822 | 0.514 | 1.535 / 56 | element 3, asphere |
| 7 | -0.807 | 0.527 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.16648 | 1.7586E-03 | 1.0849E-02 | 0 |
| 3 | 0 | -4.9728E-01 | 1.3688E+00 | -1.0073E+01 |
| 4 | 0 | -3.2199E+00 | 2.1591E+00 | -1.4118E+01 |
| 5 | -1.0793 | -1.9043E+00 | 7.2378E+00 | 0 |
| 6 | 0 | -5.0898E-02 | -5.7403E-02 | 0 |
| 7 | -0.1634 | 3.177E-02 | 1.9628E-02 | 1.8346E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.84 | mm | 0.0147 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.53 | mm | 0.0122 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
