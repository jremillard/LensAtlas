# Miniature camera lens, 5 elements, 3.6 mm, f/2.24

- lens: US10830998B2/embodiment-6
- source: US10830998B2
- example: Embodiment 6, TABLE-US-00026 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: 2.24
- half_field_deg: 39.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD from the patent "Imaging
lens and imaging device having the same". It has 5 elements and 9 aspheric surfaces. The focal
length is 3.6 mm at f/2.24, with a half field of 39.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 2.011 | 0.64 | 1.5439 / 56 | element 1, asphere |
| 3 | -10.84 | 0.122 | air | asphere |
| 4 | 53.77 | 0.407 | 1.6613 / 20.4 | element 2, asphere |
| 5 | 3.124 | 0.389 | air | asphere |
| 6 | 19.117 | 1.29 | 1.5439 / 56 | element 3, asphere |
| 7 | -1.556 | 0.664 | air | asphere |
| 8 | -2.519 | 0.256 | 1.5346 / 56.2 | element 4, asphere |
| 9 | 18.495 | 0.187 | air | asphere |
| 10 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.027 | 1.56437 / 37.9 | element 5 |
| 12 | 2.772 | 0.466 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.4784 | -4.4401E-04 | 2.0605E-04 | 4.0137E-04 | 2.443E-03 | -1.4565E-03 | -8.6186E-03 | -1.1663E-03 |
| 3 | 0 | 2.0007E-03 | 6.4904E-03 | 6.3966E-03 | -6.1944E-03 | -9.1652E-03 | -4.6423E-03 | 5.7012E-04 |
| 4 | 0 | 6.6483E-03 | -1.0169E-02 | 4.2159E-03 | 2.9793E-03 | 2.3254E-03 | 6.3797E-04 | 1.0138E-03 |
| 5 | 1.0277 | 4.5031E-03 | 7.9906E-05 | -6.2148E-04 | 3.9009E-03 | 3.3137E-03 | 4.0676E-03 | -5.7584E-05 |
| 6 | 0 | -2.7621E-03 | -1.1219E-03 | -1.0682E-03 | -9.556E-04 | -5.6512E-04 | -3.7399E-04 | -1.2868E-04 |
| 7 | -2.2235 | -1.1685E-03 | -2.9896E-03 | -8.5393E-04 | -2.1567E-04 | 2.1443E-05 | 4.5127E-05 | 3.9739E-05 |
| 8 | -1.9574 | 2.8608E-03 | -9.0566E-03 | -1.1896E-03 | -2.0943E-04 | -1.1036E-03 | -1.8338E-04 | -1.4938E-04 |
| 9 | 25.329 | 4.8382E-04 | 9.3431E-03 | -2.4243E-03 | -1.7758E-03 | -3.0066E-04 | 5.8852E-05 | 3.8191E-06 |
| 12 | -11.467 | 3.9722E-02 | -5.4082E-02 | 9.8515E-03 | 3.8126E-04 | 1.0447E-03 | -4.4782E-04 | -1.4594E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | -6.894E-04 | -1.4694E-04 | -3.4426E-04 | -2.8728E-04 | -6.2343E-04 | 8.1555E-05 | 2.264E-04 |
| 3 | 7.2307E-04 | -7.9639E-04 | -3.3375E-04 | -1.0027E-03 | 3.7538E-05 | 5.5961E-04 | -2.8862E-04 |
| 4 | 1.0538E-03 | -1.0736E-04 | -1.3048E-04 | -3.1649E-04 | 1.5076E-04 | -1.45E-04 | -7.3482E-05 |
| 5 | 1.1707E-04 | 5.6026E-04 | 4.2668E-04 | 3.1454E-04 | 1.5072E-04 | 5.3123E-05 | -1.5073E-04 |
| 6 | -4.8799E-05 | 1.3761E-05 | 6.6692E-05 | 3.6901E-05 | 6.4522E-05 | 1.7315E-05 | 1.1023E-05 |
| 7 | 1.1086E-05 | -2.197E-06 | 1.4185E-06 | 3.8094E-07 | 1.3027E-06 | 9.5268E-07 | -2.6847E-07 |
| 8 | 1.146E-04 | -1.8784E-05 | -2.7971E-05 | 3.8446E-06 | -1.0536E-05 | 6.1499E-06 | -2.0067E-06 |
| 9 | 2.722E-07 | 4.8738E-06 | 4.2668E-07 | -5.3922E-08 | -7.2172E-08 | -2.7927E-08 | -1.8103E-08 |
| 12 | -7.9738E-06 | 7.7022E-07 | 1.8605E-06 | 2.5611E-07 | 3.0121E-08 | 1.5966E-08 | -2.1832E-09 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 |
| 4 | 3.5533E-04 | -1.6567E-04 | 1.8028E-04 | -1.0412E-04 |
| 5 | -7.4527E-06 | -5.016E-05 | -1.157E-04 | -3.2755E-05 |
| 6 | 1.3866E-05 | 1.2977E-06 | -2.8079E-06 | -4.6005E-06 |
| 7 | 1.0025E-07 | -1.5439E-07 | 2.9873E-08 | 1.9949E-08 |
| 8 | 6.1179E-07 | -2.0467E-07 | -1.6129E-08 | -4.5414E-08 |
| 9 | -5.7517E-09 | 1.2939E-09 | -1.8109E-11 | 4.4835E-10 |
| 12 | -4.1265E-10 | -8.0661E-10 | -8.4559E-11 | -3.6474E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.051 | printed | TABLE-US-00026 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.91 | mm | 0.0393 | printed | TABLE-US-00026 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.05 deg | 2.946 | mm | 0.0589 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
