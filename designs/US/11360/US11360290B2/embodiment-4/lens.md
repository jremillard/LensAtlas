# Infrared lens, 3 elements, 3.49 mm, f/2.91

- lens: US11360290B2/embodiment-4
- source: US11360290B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: infrared lens
- elements: 3
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.49
- f_number: 2.91
- half_field_deg: 7.7
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, projection apparatus,
detecting module and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 3.49 mm at f/2.91, with a half field of 7.7 degrees.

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
| 1 | infinity | -0.198 | air | stop |
| 2 | 0.98 | 1.1 | 1.641 / 19.4 | element 1, asphere |
| 3 | 4.747 | 0.049 | air | asphere |
| 4 | 1.143 | 0.249 | 1.641 / 19.4 | element 2, asphere |
| 5 | 0.418 | 0.927 | air | asphere |
| 6 | -7.042 | 0.646 | 1.641 / 19.4 | element 3, asphere |
| 7 | -0.998 | 0.229 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.19305 | 1.253E-02 | 1.5918E-02 | 0 | 0 |
| 3 | -98.972 | -4.0462E-02 | -4.3006E-02 | -6.5113E+00 | 8.8257E+00 |
| 4 | 4.1263 | -1.6636E+00 | -1.8618E+00 | -9.1243E+00 | -6.6654E+00 |
| 5 | -0.57793 | -9.4061E-01 | -1.4384E+00 | 4.9643E+00 | 0 |
| 6 | -99 | -7.4709E-02 | 1.4448E-01 | 0 | 0 |
| 7 | -0.10783 | 8.3248E-03 | 4.1756E-02 | 2.4996E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.49 | mm | 0.014 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.73 | mm | 0.0138 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.19 | mm | 0.00952 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.74 | mm | 0.0139 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
