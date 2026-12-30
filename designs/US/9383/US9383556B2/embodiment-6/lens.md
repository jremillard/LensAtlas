# Infrared lens, 4 elements, 5.57 mm, f/2.55

- lens: US9383556B2/embodiment-6
- source: US9383556B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 5.57
- f_number: 2.55
- half_field_deg: 30.1
- wavelength_um: 0.86
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens system, imaging device
and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length is 5.57 mm at
f/2.55, with a half field of 30.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.86 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.374 | air | stop |
| 2 | 1.776 | 0.892 | 1.535 / 62.9 | element 1, asphere |
| 3 | 7.708 | 0.698 | air | asphere |
| 4 | -1.729 | 0.536 | 1.619 / 23.5 | element 2, asphere |
| 5 | -1.946 | 0.337 | air | asphere |
| 6 | -1.675 | 0.608 | 1.569 / 30.2 | element 3, asphere |
| 7 | -1.516 | 1.11 | air | asphere |
| 8 | -2.518 | 0.4 | 1.523 / 55.8 | element 4, asphere |
| 9 | -14.639 | 0.6 | air | asphere |
| 10 | infinity | 0.1 | 1.506 / 56.8 |  |
| 11 | infinity | 0.829 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.62631 | 1.9453E-02 | -1.272E-02 | 3.8693E-02 | -4.2778E-02 | 2.4561E-02 | -6.2831E-03 | 0 |
| 3 | -19.971 | 5.6481E-03 | -2.5559E-02 | 2.9807E-02 | -2.2725E-02 | 4.391E-04 | 0 | 0 |
| 4 | -0.76679 | -4.6694E-03 | 4.354E-02 | -1.2582E-01 | 1.3687E-01 | -5.8581E-02 | 0 | 0 |
| 5 | -13.88 | -1.4801E-01 | 3.0495E-01 | -3.3256E-01 | 2.0962E-01 | -6.8779E-02 | 1.062E-02 | 0 |
| 6 | 0.15936 | 9.986E-02 | -2.583E-02 | 6.5435E-02 | -7.9912E-02 | 3.0144E-02 | -2.3233E-03 | 0 |
| 7 | -7.8955 | -1.7976E-01 | 2.0609E-01 | -1.5744E-01 | 9.2161E-02 | -4.0336E-02 | 1.0528E-02 | -1.1362E-03 |
| 8 | -0.95582 | 3.7947E-02 | -3.4194E-03 | -1.6448E-03 | 1.9802E-04 | 3.52E-05 | -4.1954E-06 | 0 |
| 9 | -1.8763 | -3.694E-03 | 2.9676E-03 | -1.6018E-03 | -3.933E-05 | 1.0239E-04 | -1.8533E-05 | 1.1049E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.57 | mm | 0.0223 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.1 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -439.44 | mm | 3.52 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.78 | mm | 0.0942 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.88 | mm | 0.047 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A14, A16 of surfaces 4, 5, 6,
  7, 8, 9 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element2` (calculated -450.393): nearly powerless element; printed -439.44,
  the table gives -450.4.
