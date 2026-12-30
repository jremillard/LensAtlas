# Compact camera lens, 6 elements, 5.26 mm, f/2.3

- lens: US9594232B2/example-5
- source: US9594232B2
- example: Example 5, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.26
- f_number: 2.3
- wavelength_um: 0.5876
- reading: AI

## Description

A compact camera lens by Ability Enterprise from the patent "Optical lens". It has 6 elements with
12 aspheric surfaces. The focal length is 5.26 mm at f/2.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.03 | air | stop |
| 2 | 4.22 | 0.58 | 1.85 / 41.3 | asphere |
| 3 | 197.74 | 0 | air | asphere |
| 4 | 13.19 | 0.35 | 1.63 / 22.4 | asphere |
| 5 | 2.86 | 0.27 | air | asphere |
| 6 | 18.39 | 0.85 | 1.55 / 53.6 | asphere |
| 7 | -2.59 | 0.08 | air | asphere |
| 8 | 3.96 | 0.35 | 1.63 / 29.9 | asphere |
| 9 | 2.16 | 0.92 | air | asphere |
| 10 | -5.02 | 1.15 | 1.54 / 65.3 | asphere |
| 11 | -1.4 | 0.09 | air | asphere |
| 12 | -49.95 | 0.9 | 1.53 / 56.7 | asphere |
| 13 | 1.64 | 0.92 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | plane plate |
| 15 | infinity | 0.43 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -18.64 | 2.204E-02 | -1.169E-02 | 2.146E-03 | -6.917E-04 | 8.136E-05 | -1.279E-05 | 0 |
| 3 | -50 | 5.927E-03 | -6.858E-03 | 5.512E-04 | -3.752E-04 | 1.76E-04 | -3.734E-05 | 0 |
| 4 | 44.02 | -7.571E-03 | -2.028E-03 | 7.295E-04 | 8.176E-05 | -4.16E-05 | 2.191E-05 | 0 |
| 5 | -3.58 | -6.388E-03 | 2.52E-03 | -5.679E-04 | -1.149E-04 | 3.125E-05 | 5.441E-08 | 0 |
| 6 | 33.09 | 1.166E-02 | 8.346E-04 | -8.331E-05 | 1.35E-04 | 8.051E-06 | -3.356E-06 | 0 |
| 7 | -14.9 | -6.975E-03 | 7.269E-03 | -8.671E-04 | -7.769E-05 | 8.867E-05 | 6.806E-06 | 0 |
| 8 | -5.63 | -6.482E-03 | 2.231E-03 | -7.98E-04 | 8.041E-05 | -3.059E-06 | 1.507E-06 | -3.044E-07 |
| 9 | -10.06 | 1.003E-02 | -3.04E-03 | 5.775E-04 | -1.119E-04 | 1.362E-05 | -6.173E-07 | 1.533E-08 |
| 10 | 1.66 | 7.471E-03 | 2.27E-03 | 5.885E-04 | -2.774E-04 | 3.471E-05 | -1.215E-06 | -2.625E-08 |
| 11 | -3.61 | -1.701E-02 | 2.811E-03 | 9.733E-04 | -2.977E-04 | 4.309E-05 | -3.508E-06 | 1.149E-07 |
| 12 | -50 | -1.593E-02 | -2.258E-03 | 1.672E-03 | -4.173E-04 | 4.701E-05 | -1.905E-06 | 8.944E-10 |
| 13 | -7.82 | -1.841E-02 | 2.789E-03 | -3.463E-04 | 2.562E-05 | -1.386E-06 | 5.922E-08 | -1.394E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.26 | mm | 0.12098 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Indices, radii and spaces are printed with two decimals only, so the focal length and the image
  place follow only roughly.
- The focal length is the printed ratio EFL/TTL times the printed total length TTL of Table 14.
- The space between the first two lenses is printed as 0.00. The sister lens OL4 has 0.11 there and
  the printed total length also asks for more, but no value fits everything; the printed 0.00 is
  kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
