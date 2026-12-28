# Zoom lens, 5 elements, 9.99 to 9.79 mm, f/2.8

- lens: US10386605B2/embodiment-7
- source: US10386605B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: zoom lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 9.99 to 9.79
- f_number: 2.8
- half_field_deg: 14.1 to 13.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing assembly, image
capturing apparatus, and electronic device comprising five-lens system having inflection point". It
has 5 elements and 10 aspheric surfaces. The focal length is 9.99 to 9.79 mm at f/2.8, with a half
field of 14.1 to 13.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d5 | d17 |
|---|---|---|---|---|---|---|
| 1 | 9.99 | 2.8 | 14.1 | infinity | 0.367 | 0.682 |
| 2 | 9.79 | 2.8 | 13.9 | 400 | 0.42 | 0.685 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | 1.66 / 20.4 |  |
| 2 | infinity | 1.024 | air |  |
| 3 | infinity | -0.724 | air | stop |
| 4 | 2.608 | 2.106 | 1.544 / 55.9 | element 1, asphere |
| 5 | -49.903 | d5 | air | asphere |
| 6 | -2.193 | 0.461 | 1.66 / 20.4 | element 2, asphere |
| 7 | -6.505 | 0.144 | air | asphere |
| 8 | 8.55 | 0.626 | 1.66 / 20.4 | element 3, asphere |
| 9 | -8.918 | 0.348 | air | asphere |
| 10 | -1.946 | 0.514 | 1.615 / 26 | element 4, asphere |
| 11 | -4.198 | 0.126 | air | asphere |
| 12 | 11.083 | 0.441 | 1.544 / 55.9 | element 5, asphere |
| 13 | 15.791 | 0.2 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 5.1 | 1.544 / 55.9 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0.3217 | -2.2026E-03 | 5.9217E-05 | -1.7406E-04 | 4.4954E-05 | -5.9234E-06 | 0 |
| 5 | 46.331 | 1.9264E-02 | -2.0933E-03 | 1.1625E-03 | -3.8814E-04 | 3.2638E-04 | 0 |
| 6 | -13.677 | 7.6874E-02 | -6.6196E-02 | 3.2657E-02 | -7.6745E-03 | 6.9543E-04 | 0 |
| 7 | -47.935 | 2.8271E-01 | -3.6008E-01 | 2.9193E-01 | -1.6195E-01 | 5.5728E-02 | -8.2978E-03 |
| 8 | 27.944 | 7.5942E-02 | -2.2878E-01 | 2.0959E-01 | -1.1951E-01 | 4.3388E-02 | -6.7369E-03 |
| 9 | 30.324 | -5.253E-02 | -1.062E-03 | 3.428E-02 | -5.055E-03 | -7.0112E-03 | 2.4665E-03 |
| 10 | -4.0348 | 2.1838E-02 | 4.2724E-03 | 4.0614E-02 | -4.4695E-02 | 1.6927E-02 | -2.694E-03 |
| 11 | -16.12 | 3.078E-02 | 4.6343E-02 | -7.2748E-02 | 4.0027E-02 | -1.0491E-02 | 1.0746E-03 |
| 12 | -6.8825 | -1.0981E-01 | 7.4213E-02 | -8.9219E-02 | 5.2804E-02 | -1.3026E-02 | 1.1762E-03 |
| 13 | 72.913 | -8.4919E-02 | 3.4875E-02 | -2.9555E-02 | 1.6995E-02 | -4.7038E-03 | 5.2824E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.99 | mm | 0.04 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.62 | mm | 0.037 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.24 | mm | 0.0419 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.71 | mm | 0.0537 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.46 | mm | 0.0517 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 66.19 | mm | 0.53 | printed | TABLE-US-00018 or the text next to it |
| f_2 | focal length | position 2 | 9.79 | mm | 0.0392 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses, distance to the image, object distance.
