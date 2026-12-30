# Miniature camera lens, 5 elements, 3.05 mm, f/2.6

- lens: US12181632B2/table-7
- source: US12181632B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.05
- f_number: 2.6
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY SEMICONDUCTOR SOLUTIONS CORPORATION from the patent "Imaging device
and imaging apparatus". It has 5 elements and 6 aspheric surfaces. The focal length is 3.05 mm at
f/2.6, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number 2.6 (focal length divided by entrance pupil diameter).
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.258 | 0.087 | 1.50 / 60.0 | element 1, asphere |
| 2 | 0.605 | 1.616 | 1.69 / 53.2 | element 2, asphere |
| 3 | -0.647 | 0.157 | 1.50 / 30.0 | element 3, asphere |
| 4 | -3.195 | 0.844 | air | asphere |
| 5 | -2.530 | 0.3 | 1.51 / 56 | element 4, asphere |
| 6 | 3.501 | 0.346 | air | asphere |
| 7 | infinity | 0.05 | 1.47 / 65.4 | cover glass, element 5 |
| 8 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1 | 6.97393E-01 | -4.04942E+00 | 1.21039E+01 | -1.48109E+01 |
| 2 | -0.446 | -2.44974E+00 | 1.32387E+01 | -5.26907E+01 | 8.80575E+01 |
| 3 | -0.849 | 1.50537E-01 | -3.16171E-01 | -1.94175E-01 | 5.67611E-01 |
| 4 | -1 | -1.55E-02 | 1.50869E-01 | -9.71847E-02 | 2.92929E-02 |
| 5 | 1 | -3.8353E-02 | 1.75608E-02 | 7.33551E-03 | -9.55173E-04 |
| 6 | -0.775 | -5.09376E-02 | 7.19078E-03 | 2.25883E-04 | -1.49326E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.05 | mm | 0.09 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 1.2 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- The image lies on the back of the cover glass of 0.050: the thicknesses add up to 3.4, the printed
  total length H. The rays meet 0.066 behind that place, with the printed indices of two decimals.
- `f`: the printed 3.05 is the focal length inside the cover glass, where the image lies: 1.47 times
  the one in air. The table gives 3.128 mm in the glass and 2.128 mm in air. The entrance pupil
  diameter here is 3.05 / 2.6; the patent does not say which focal length its F-number means.
