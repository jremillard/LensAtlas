# Infrared lens, 4 elements, 3.31 mm, f/1.39

- lens: US10302916B2/embodiment-1
- source: US10302916B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.31
- f_number: 1.39
- half_field_deg: 33.6
- wavelength_um: 0.85
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens system,
image capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 3.31 mm at f/1.39, with a half field of 33.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.85 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.003 | air | stop |
| 2 | 2.645 | 0.833 | 1.548 / 40.4 | element 1, asphere |
| 3 | -21.655 | 0.147 | air | asphere |
| 4 | infinity | 0.274 | air |  |
| 5 | -95.238 | 0.29 | 1.647 / 19.5 | element 2, asphere |
| 6 | 142.857 | 0.615 | air | asphere |
| 7 | -0.833 | 0.456 | 1.548 / 40.4 | element 3, asphere |
| 8 | -1.062 | -0.553 | air | asphere |
| 9 | infinity | 0.597 | air |  |
| 10 | 1.546 | 1.069 | 1.647 / 19.5 | element 4, asphere |
| 11 | 1.792 | 1 | air | asphere |
| 12 | infinity | 0.3 | 1.51 / 64.2 |  |
| 13 | infinity | 0.072 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.1547 | 4.6806E-02 | -3.0515E-02 | -1.0229E-02 | 1.5433E-02 | -8.9775E-03 | 1.1879E-06 | 0 |
| 3 | -23.073 | -2.4862E-02 | -5.5807E-02 | 2.6331E-02 | -9.4641E-03 | 9.9636E-04 | -2.8657E-06 | 0 |
| 5 | 6 | 7.0417E-02 | -3.2037E-01 | 3.5737E-01 | -2.9721E-01 | 1.3723E-01 | -2.2846E-02 | 0 |
| 6 | 2 | 1.1148E-01 | -2.0553E-01 | 9.4106E-02 | 5.5746E-02 | -1.0938E-01 | 5.6059E-02 | -9.2752E-03 |
| 7 | -0.9997 | 5.1892E-01 | -7.2258E-01 | 6.4627E-01 | -3.1417E-01 | 8.5786E-02 | -1.0773E-02 | 1.6366E-04 |
| 8 | -0.6018 | 1.8112E-01 | -3.4049E-01 | 5.5632E-01 | -5.5749E-01 | 3.3579E-01 | -1.0072E-01 | 1.1588E-02 |
| 10 | -1.9751 | -1.4915E-01 | 8.4969E-02 | -3.3056E-02 | 6.4685E-03 | 6.3911E-06 | -2.5169E-04 | 3.2199E-05 |
| 11 | -0.63848 | -1.4883E-01 | 6.4422E-02 | -2.6382E-02 | 6.8338E-03 | -1.009E-03 | 6.3391E-05 | -1.0794E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.31 | mm | 0.0132 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.35 | mm | 0.0348 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -88.3 | mm | 0.706 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -23.66 | mm | 0.189 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.42 | mm | 0.0514 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element3` (calculated -23.8898): element 3 is a weak lens; its printed focal
  length is very sensitive to the rounding of radii, thickness and index (calculated -23.89, printed
  -23.66).
