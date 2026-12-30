# Projection lens with an image inside, 17 elements, 1 mm, f/2.41

- lens: US10871638B2/example-2
- source: US10871638B2
- example: Example 2, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.41
- half_field_deg: 68.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 17 elements with 6 aspheric surfaces. The
focal length is 1 mm at f/2.41, with a half field of 68.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 201 from surface 1.
- Stop: 1.5 behind surface 26, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.0172 | 0.6705 | 1.53158 / 55.08 | asphere |
| 2 | 686.8633 | 1.8474 | air | asphere |
| 3 | 13.1134 | 0.4124 | 1.58913 / 61.13 |  |
| 4 | 4.0678 | 0.7622 | air |  |
| 5 | 6.4589 | 0.2849 | 1.8919 / 37.13 |  |
| 6 | 3.2021 | 0.747 | air |  |
| 7 | 6.2815 | 0.2319 | 1.71299 / 53.87 |  |
| 8 | 2.6602 | 1.0792 | air |  |
| 9 | 3.621 | 0.4134 | 1.58573 / 59.70 | asphere |
| 10 | 3.3516 | 1.3409 | air | asphere |
| 11 | infinity | 3.4865 | 1.56883 / 56.04 | plane plate |
| 12 | infinity | 0.2682 | air |  |
| 13 | 6.3502 | 1.8775 | 1.7725 / 49.60 |  |
| 14 | -5.2028 | 0.2682 | 1.7552 / 27.51 |  |
| 15 | -12.2145 | 1.9707 | air |  |
| 16 | 6.2471 | 1.8785 | 1.497 / 81.54 |  |
| 17 | -3.249 | 0.2252 | 1.84666 / 23.78 |  |
| 18 | -8.7987 | 2.9636 | air |  |
| 19 | -4.4943 | 0.5464 | 1.6935 / 53.18 | asphere |
| 20 | -2.6819 | 8.7512 | air | asphere |
| 21 | -20.0883 | 1.5047 | 1.7725 / 49.60 |  |
| 22 | -8.3163 | 14.0409 | air |  |
| 23 | 77.382 | 0.945 | 1.8061 / 33.27 |  |
| 24 | -27.3492 | 13.6714 | air |  |
| 25 | 3.5893 | 0.4631 | 1.51742 / 52.43 |  |
| 26 | 4.3937 | 5.5025 | air |  |
| 27 | -3.3121 | 0.2084 | 1.85478 / 24.80 |  |
| 28 | 15.2642 | 0.0259 | air |  |
| 29 | 17.7844 | 1.0871 | 1.497 / 81.54 |  |
| 30 | -4.6622 | 0.0041 | air |  |
| 31 | 23.3221 | 1.072 | 1.497 / 81.54 |  |
| 32 | -6.4843 | 4.2135 | air |  |
| 33 | 20.8547 | 0.9882 | 1.89286 / 20.36 |  |
| 34 | -22.7102 | 3.0842 | air |  |
| 35 | infinity | 11.8003 | 1.51633 / 64.14 | plane plate |
| 36 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -13.5428976 | 1.05602474E-02 | 9.55579651E-04 | -6.43015389E-04 | 1.13109956E-04 | -3.81445147E-06 | -2.38351866E-06 | 3.94327461E-07 | 1.24079221E-08 | -7.66002252E-09 | 2.73119271E-10 | 6.44673173E-11 | -4.20770176E-12 | -2.08850073E-13 | 1.75846736E-14 |
| 2 | -16 | 3.04503443E-02 | -3.50906663E-02 | 4.43153844E-02 | -3.71259683E-02 | 2.12951279E-02 | -8.67078005E-03 | 2.56052257E-03 | -5.54620706E-04 | 8.81650304E-05 | -1.01650935E-05 | 8.26667339E-07 | -4.49279807E-08 | 1.4635236E-09 | -2.15981067E-11 |
| 9 | 0 | 0 | -2.09021875E-02 | 0 | 3.65640647E-04 | 0 | 3.90485521E-04 | 0 | -3.64051472E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | -1.87380139E-02 | 0 | 2.36757605E-04 | 0 | 5.06488383E-04 | 0 | -6.36910953E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 19 | -16 | -3.52510142E-02 | 7.65700909E-02 | -6.31865404E-02 | -2.31274643E-03 | 4.10452869E-02 | -2.07417323E-02 | -6.15424948E-03 | 7.88178459E-03 | -1.0434645E-03 | -9.66846622E-04 | 3.28020248E-04 | 1.81934662E-05 | -2.13183148E-05 | 2.51851322E-06 |
| 20 | -3.55145419 | -4.14012658E-02 | 9.40935863E-02 | -7.44058991E-02 | 1.19536391E-02 | 2.59993151E-02 | -1.61586348E-02 | -7.53793923E-04 | 3.20069179E-03 | -5.8391509E-04 | -2.32214096E-04 | 8.04705642E-05 | 7.45405338E-07 | -2.35948314E-06 | 1.67477386E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (absolute value) |  | 1 | mm | 0.004 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric. The stop is put where a ray that is
  parallel to the axis there crosses the axis.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
