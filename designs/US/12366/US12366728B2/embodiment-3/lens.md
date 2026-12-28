# Wide-angle lens, 5 elements, 1.255 mm, f/2.25

- lens: US12366728B2/embodiment-3
- source: US12366728B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.255
- f_number: 2.25
- half_field_deg: 61.06
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, image
acquisition module and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.255 mm at f/2.25, with a half field of 61.06 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 61.065 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.098 | 0.35 | 1.536 / 54.958 | element 1, asphere |
| 2 | 0.729 | 0.338 | air | asphere |
| 3 | 0.995 | 0.569 | 1.661 / 20.37 | element 2, asphere |
| 4 | 1.643 | 0.231 | air | asphere |
| 5 | infinity | 0.016 | air | stop in the patent, stop |
| 6 | 3.043 | 0.844 | 1.535 / 55.74 | 5 in the patent, element 3, asphere |
| 7 | -0.9 | 0.05 | air | 6 in the patent, asphere |
| 8 | -2.173 | 0.348 | 1.661 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 13.171 | 0.388 | air | 8 in the patent, asphere |
| 10 | 0.794 | 0.796 | 1.537 / 54.3 | 9 in the patent, element 5, asphere |
| 11 | 1.695 | 0.323 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.517 / 64.167 | 11 in the patent |
| 13 | infinity | 0.385 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 19.01 | 1.504E-01 | -2.572E-01 | 2.756E-01 | -1.881E-01 | 8.579E-02 | -2.606E-02 | 5.049E-03 |
| 2 | -1.284 | 2.757E-01 | 7.254E-01 | -1.19E+01 | 5.319E+01 | -1.408E+02 | 2.481E+02 | -2.816E+02 |
| 3 | 0.06347 | -5.91E-02 | 6.562E-01 | -1.229E+01 | 8.455E+01 | -3.196E+02 | 7.428E+02 | -1.056E+03 |
| 4 | 5.912 | -2.462E-01 | 1.667E+01 | -3.256E+02 | 3.974E+03 | -3.028E+04 | 1.453E+05 | -4.264E+05 |
| 6 | 0.7007 | 3.396E-01 | -1.55E+01 | 3.986E+02 | -6.023E+03 | 5.539E+04 | -3.157E+05 | 1.085E+06 |
| 7 | 0.2152 | -4.204E-01 | 1.866E+00 | 2.95E+01 | -4.581E+02 | 2.673E+03 | -8.563E+03 | 1.593E+04 |
| 8 | -4.115 | -1.402E+00 | 1.118E+01 | -6.308E+01 | 2.102E+02 | -4.914E+02 | 8.965E+02 | -1.319E+03 |
| 9 | 71.85 | -1.516E+00 | 7.689E+00 | -3.323E+01 | 1.075E+02 | -2.443E+02 | 3.7E+02 | -3.516E+02 |
| 10 | -4.278 | -1.589E-01 | 2.061E-01 | -3.011E-01 | 3.911E-01 | -4.025E-01 | 2.836E-01 | -1.255E-01 |
| 11 | -8.525 | -1.76E-01 | 2.251E-01 | -2.583E-01 | 2.06E-01 | -1.028E-01 | 2.841E-02 | -3.25E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -5.609E-04 | 2.684E-05 |
| 2 | 1.847E+02 | -5.272E+01 |
| 3 | 8.477E+02 | -2.966E+02 |
| 4 | 6.989E+05 | -4.91E+05 |
| 6 | -2.046E+06 | 1.613E+06 |
| 7 | -1.619E+04 | 6.975E+03 |
| 8 | 1.345E+03 | -6.351E+02 |
| 9 | 1.889E+02 | -4.358E+01 |
| 10 | 3.082E-02 | -3.151E-03 |
| 11 | -1.681E-04 | 5.382E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.255 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.413 | mm | 0.0113 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.831 | mm | 0.0226 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.402 | mm | 0.0112 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.798 | mm | 0.0224 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.126 | mm | 0.017 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: object distance.
