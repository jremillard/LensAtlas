# Lithography lens, 28 elements, magnification -0.4, NA 0.3, 248 nm

- lens: US6717651B2/table-2
- source: US6717651B2
- example: Table 2 in text.md
- type: lithography lens
- elements: 28
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1369.2
- magnification: -0.4
- wavelength_um: 0.248
- reading: AI

## Description

A lithography lens by Nikon Corporation from the patent "Exposure apparatus, method for
manufacturing thereof and method for manufacturing microdevice". It has 28 elements with spherical
surfaces only. The focal length is 1369.2 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index of silica glass at 248 nm.

## System

- Object at a distance of 100.54099 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.12.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 23.49989 | 1.508389 | element 1 |
| 2 | 327.21806 | 16.60623 | air |  |
| 3 | 745.99255 | 24.29147 | 1.508389 | element 2 |
| 4 | -792.674 | 1 | air |  |
| 5 | 477.75742 | 25.30887 | 1.508389 | element 3 |
| 6 | -1067.61 | 1 | air |  |
| 7 | 397.56382 | 26.07925 | 1.508389 | element 4 |
| 8 | -1506.228 | 1 | air |  |
| 9 | 308.67554 | 27.77416 | 1.508389 | element 5 |
| 10 | -1711.865 | 1 | air |  |
| 11 | 255.43901 | 19.44571 | 1.508389 | element 6 |
| 12 | 134.49939 | 21.21029 | air |  |
| 13 | 392.48722 | 17.71194 | 1.508389 | element 7 |
| 14 | 166.81409 | 21.72514 | air |  |
| 15 | 2316.17366 | 17.02197 | 1.508389 | element 8 |
| 16 | 257.8257 | 58.8623 | air |  |
| 17 | -127.30481 | 18.70569 | 1.508389 | element 9 |
| 18 | -2339.587 | 12.42892 | air |  |
| 19 | -327.18173 | 20.59271 | 1.508389 | element 10 |
| 20 | -620.90663 | 37.00065 | air |  |
| 21 | -1533.812 | 30.36053 | 1.508389 | element 11 |
| 22 | -212.87813 | 1 | air |  |
| 23 | 1152.5161 | 29.21679 | 1.508389 | element 12 |
| 24 | -347.7722 | 1 | air |  |
| 25 | 366.50812 | 29.12826 | 1.508389 | element 13 |
| 26 | -816.19208 | 1 | air |  |
| 27 | 289.18973 | 25.66665 | 1.508389 | element 14 |
| 28 | -3215.237 | 1.02318 | air |  |
| 29 | 221.16412 | 29.15903 | 1.508389 | element 15 |
| 30 | 362.33564 | 13.1969 | air |  |
| 31 | -1429.498 | 16.90899 | 1.508389 | element 16 |
| 32 | 128.70362 | 25.44667 | air |  |
| 33 | -171.4058 | 13.89425 | 1.508389 | element 17 |
| 34 | 241.11901 | 49.13964 | air |  |
| 35 | -150.49549 | 16.5889 | 1.508389 | element 18 |
| 36 | -4555.026 | 13.58757 | air |  |
| 37 | -254.20194 | 24.13589 | 1.508389 | element 19 |
| 38 | -200.61407 | 1 | air |  |
| 39 | -3182.497 | 22.23957 | 1.508389 | element 20 |
| 40 | -292.36148 | 1 | air |  |
| 41 | 2596.3187 | 32.65875 | 1.508389 | element 21 |
| 42 | -225.72431 | 1 | air |  |
| 43 | 228.47592 | 37.12921 | 1.508389 | element 22 |
| 44 | -1062.273 | 10.36255 | air |  |
| 45 | -480.45072 | 24.00219 | 1.508389 | element 23 |
| 46 | -3004.945 | 1 | air |  |
| 47 | 269.60675 | 22.95075 | 1.508389 | element 24 |
| 48 | 773.94795 | 1 | air |  |
| 49 | 318.85934 | 22.48602 | 1.508389 | element 25 |
| 50 | 462.73199 | 74.40343 | air |  |
| 51 | -786.03086 | 16.99427 | 1.508389 | element 26 |
| 52 | -365.94219 | 52.49696 | air |  |
| 53 | -149.65954 | 12.21313 | 1.508389 | element 27 |
| 54 | 459.79301 | 5.32364 | air |  |
| 55 | 99.59299 | 18.48013 | 1.508389 | element 28 |
| 56 | 794.31006 | 30 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance from the last surface to the image |  | 30 | mm | 0.001 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification is not printed. The table gives exactly -0.4000, and the image lies on the
  printed plane within 0.0001 mm.
- The number 4.44 (beta) in the table belongs to the main projection lens of the stepper, not to
  this lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
