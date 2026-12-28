# Infrared lens, 4 elements, 2.28 mm, f/1.9

- lens: US12271053B2/embodiment-2
- source: US12271053B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.28
- f_number: 1.9
- half_field_deg: 70.5
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical system,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 2.28 mm at f/1.9, with a half field of 70.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.9195 | 1.184 | 1.656 / 18.4 | element 1, asphere |
| 2 | 1.9918 | 1.501 | air | asphere |
| 3 | infinity | 0.319 | air |  |
| 4 | 2.7801 | 1.184 | 1.656 / 18.4 | element 2, asphere |
| 5 | -5.3238 | -0.132 | air | asphere |
| 6 | infinity | 0.89 | air | stop |
| 7 | -3.0755 | 1.158 | 1.656 / 18.4 | element 3, asphere |
| 8 | -1.9182 | -0.166 | air | asphere |
| 9 | infinity | 0.216 | air |  |
| 10 | 10.6704 | 0.957 | 1.535 / 56 | element 4, asphere |
| 11 | 7.3434 | 1.4 | air | asphere |
| 12 | infinity | 0.7 | 1.508 / 64.2 |  |
| 13 | infinity | 0.91 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -81.8008 | 7.46364138E-03 | 2.35777084E-05 | -6.98797457E-04 | 2.68514315E-04 | -5.59390856E-05 | 7.13315623E-06 | -5.52817999E-07 |
| 2 | -0.773013 | -2.31872065E-02 | 2.46352244E-01 | -5.77601713E-01 | 8.4027748E-01 | -7.82510644E-01 | 4.7514708E-01 | -1.87130007E-01 |
| 4 | -2.08794 | 1.03964429E-02 | -3.58459757E-02 | 1.08764902E-01 | -1.90155204E-01 | 1.76856055E-01 | -9.00198857E-02 | 2.25591025E-02 |
| 5 | 12.1947 | 1.54612083E-02 | -1.01253746E-01 | 3.31030936E-01 | -6.20022995E-01 | 6.58092437E-01 | -3.94932174E-01 | 1.22961896E-01 |
| 7 | -1.81343 | -3.92999387E-02 | 3.19679257E-02 | -9.34853474E-02 | 1.11E-01 | -6.80853613E-02 | 1.92084766E-02 | -1.65692713E-03 |
| 8 | -4.06092 | -2.69845602E-02 | -8.93117587E-03 | 3.02502483E-02 | -2.75E-02 | 1.34707809E-02 | -3.23758994E-03 | 3.06186338E-04 |
| 10 | -28.2143 | -3.07141779E-03 | 1.06628179E-02 | -9.21266828E-03 | 5.89E-03 | -2.14276795E-03 | 4.4399625E-04 | -4.89670037E-05 |
| 11 | 3.61394 | -3.2480988E-02 | -7.10437866E-03 | 2.89452139E-02 | -2.72E-02 | 1.42436309E-02 | -4.49681473E-03 | 8.45986568E-04 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 1 | 2.38922827E-08 | -4.41469472E-10 | 0 |
| 2 | 4.60723951E-02 | -6.44702207E-03 | 3.91572286E-04 |
| 4 | -2.13961031E-03 | 0 | 0 |
| 5 | -1.50222258E-02 | 0 | 0 |
| 7 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 |
| 10 | 2.20749328E-06 | 0 | 0 |
| 11 | -8.70548238E-05 | 3.75517386E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.28 | mm | 0.00912 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.69 | mm | 0.0215 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.95 | mm | 0.0236 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.56 | mm | 0.0445 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -48.91 | mm | 0.391 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
