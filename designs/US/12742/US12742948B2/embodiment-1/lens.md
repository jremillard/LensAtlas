# Wide-angle lens, 7 elements, 4.001 mm, f/2.6

- lens: US12742948B2/embodiment-1
- source: US12742948B2
- example: Embodiment 1, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.001
- f_number: 2.6
- half_field_deg: 77.825
- wavelength_um: 0.55
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 7
elements and 12 aspheric surfaces. The focal length is 4.001 mm at f/2.6, with a half field of
77.825 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.389 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 77.825 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.699 | 1.386 | 1.6385 / 55.47 | element 1 |
| 2 | 6.239 | 4.507 | air |  |
| 3 | -40 | 4.768 | 1.661 / 20.53 | element 2, asphere |
| 4 | 8.127 | 0.2 | air | asphere |
| 5 | 4.013 | 3.45 | 1.6153 / 25.94 | element 3, asphere |
| 6 | -420.689 | 0.449 | air | asphere |
| 7 | 7.195 | 1.728 | 1.6192 / 63.85 | element 4, asphere |
| 8 | -4.543 | 0.115 | air | asphere |
| 9 | 14.177 | 0.62 | 1.661 / 20.53 | element 5, asphere |
| 10 | 3.636 | 0.747 | air | asphere |
| 11 | 181.856 | 1.056 | 1.5346 / 55.69 | element 6, asphere |
| 12 | -9.665 | 1.599 | air | asphere |
| 13 | 4.691 | 0.884 | 1.6153 / 25.94 | element 7, asphere |
| 14 | 2.731 | 0.407 | air | asphere |
| 15 | infinity | 0.3 | 1.5233 / 54.52 |  |
| 16 | infinity | 0.959 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 44.91 | 1.791E-03 | -7.379E-05 | 4.909E-06 | -3.296E-07 | 1.82E-08 | -7.311E-10 | 1.845E-11 | -2.516E-13 | 1.332E-15 |
| 4 | -1.898 | 1.005E-02 | -1.423E-03 | 6.767E-04 | -2.182E-04 | 5.587E-05 | -9.208E-06 | 8.752E-07 | -4.383E-08 | 8.961E-10 |
| 5 | 0.4571 | 3.399E-03 | -1.253E-03 | 3.695E-04 | -8.297E-05 | 2.019E-05 | -3.838E-06 | 4.123E-07 | -2.141E-08 | 4.167E-10 |
| 6 | 95 | -8.704E-03 | -9.645E-04 | 5.093E-03 | -5.165E-03 | 3.099E-03 | -1.13E-03 | 2.437E-04 | -2.816E-05 | 1.332E-06 |
| 7 | -5.588 | -1.064E-02 | -1.501E-04 | 1.49E-03 | -1.322E-03 | 5.836E-04 | -1.298E-04 | 1.087E-05 | 0 | 0 |
| 8 | -14.19 | -2.977E-02 | 1.042E-02 | -4.013E-03 | 1.037E-03 | -1.647E-04 | 1.339E-05 | -5.101E-07 | 0 | 0 |
| 9 | 24.3 | -2.737E-02 | 8.129E-03 | -3.222E-03 | 1.073E-03 | -2.91E-04 | 5.849E-05 | -8.188E-06 | 6.958E-07 | -2.794E-08 |
| 10 | -6.191 | -4.575E-03 | 1.773E-03 | -4.418E-04 | 7.254E-05 | -9.332E-06 | 9.127E-07 | -6.543E-08 | 3.285E-09 | -9.075E-11 |
| 11 | -90 | -7.911E-03 | 3.395E-03 | -1.163E-03 | 3.424E-04 | -6.861E-05 | 8.962E-06 | -7.323E-07 | 3.37E-08 | -6.595E-10 |
| 12 | -5.607 | -1.307E-02 | 3.417E-03 | -7.412E-04 | 1.341E-04 | -1.629E-05 | 1.405E-06 | -8.354E-08 | 2.805E-09 | -3.481E-11 |
| 13 | -13.12 | -2.14E-02 | 4.411E-04 | 3.349E-04 | -6.303E-05 | 6.13E-06 | -3.562E-07 | 1.229E-08 | -2.319E-10 | 1.836E-12 |
| 14 | -4.099 | -1.76E-02 | 2.273E-03 | -2.166E-04 | 1.467E-05 | -7.017E-07 | 2.27E-08 | -4.656E-10 | 5.475E-12 | -2.911E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.001 | mm | 0.016 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Image height 3.03 mm (half of the printed image circle).
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
