# Camera lens, 7 elements, 5.7 mm, f/2.86

- lens: US7218455B2/example-1
- source: US7218455B2
- example: Example 1 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.7
- f_number: 2.86
- half_field_deg: 32.27
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 7
elements and 5 aspheric surfaces. The focal length is 5.7 mm at f/2.86, with a half field of 32.27
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 15.015 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.27 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.397 | 0.8 | 1.883 / 40.805 | element 1 |
| 2 | 12.619 | 2.38 | air |  |
| 3 | infinity | 10.8 | 1.84666 / 23.785 |  |
| 4 | infinity | 0.8 | air |  |
| 5 | infinity | 1.2 | 1.80611 / 40.734 | element 2 |
| 6 | 7.72 | 1.277 | air | asphere |
| 7 | 11.781 | 2.42 | 1.84666 / 23.785 | element 3 |
| 8 | 83.023 | 16.215 | air |  |
| 9 | 9.34 | 2.98 | 1.58313 / 59.461 | element 4, asphere |
| 10 | -12.556 | 0.189 | air | asphere |
| 11 | 23.184 | 2.761 | 1.883 / 40.805 | element 5 |
| 12 | -5.745 | 0.6 | 1.68893 / 31.161 | element 6 |
| 13 | 5.289 | 5.673 | air |  |
| 14 | -30.024 | 2.4 | 1.5247 / 56.236 | element 7, asphere |
| 15 | -10.101 | 2.765 | air | asphere |
| 16 | infinity | 1.9 | 1.5168 / 64.198 |  |
| 17 | infinity | 0.6 | air |  |
| 18 | infinity | 0.7 | 1.5168 / 64.198 |  |
| 19 | infinity | 1.2299 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -2.39311E-04 | 3.18624E-06 | -3.79914E-07 | 8.92399E-09 |
| 9 | 0 | -7.5749E-04 | 1.93278E-06 | -1.2627E-06 | 3.87595E-08 |
| 10 | 0 | 5.72216E-05 | 1.0071E-05 | -1.49039E-06 | 6.24086E-08 |
| 14 | 0 | -3.57224E-04 | -1.523E-05 | 3.30159E-07 | 4.26738E-08 |
| 15 | 0 | 1.83707E-04 | -3.10891E-05 | 1.41807E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.7 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US07218455-1.ZMX` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 15: 2.765 here, 2.60929 there.
