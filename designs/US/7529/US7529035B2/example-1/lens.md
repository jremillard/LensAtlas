# Zoom lens, 8 elements, 5 to 13.74 mm, f/3.55 to 6.98

- lens: US7529035B2/example-1
- source: US7529035B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 13.74
- f_number: 3.55 to 6.98
- half_field_deg: 30.93 to 11.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens system and image pickup device".
It has 8 elements and 9 aspheric surfaces. The focal length is 5 to 13.74 mm at f/3.55 to 6.98, with
a half field of 30.93 to 11.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5 | 3.55 | 30.925 | 1.025 | 5.313 | 0.715 | 0.498 |
| 2 | 8.74 | 5.14 | 17.64 | 2.462 | 1.599 | 2.992 | 0.497 |
| 3 | 13.74 | 6.98 | 11.45 | 1.025 | 0.4 | 5.627 | 0.497 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 0.5 | 1.883 / 40.8 | element 1 |
| 2 | 16.961 | 0.569 | air |  |
| 3 | infinity | 4.88 | 1.90366 / 31.32 |  |
| 4 | infinity | d4 | air |  |
| 5 | -6.483 | 0.5 | 1.7725 / 49.36 | element 2, asphere |
| 6 | 25.361 | 0.01 | 1.514 / 42.83 | element 3 |
| 7 | 25.361 | 0.844 | 1.90366 / 31.32 | element 4 |
| 8 | -17.396 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 2.529 | 1.394 | 1.51835 / 70.3 | element 5, asphere |
| 11 | -7.029 | 0.509 | air | asphere |
| 12 | 39.27 | 0.7 | 1.6355 / 23.89 | element 6, asphere |
| 13 | 5.349 | 0.452 | air | asphere |
| 14 | infinity | 2.192 | air |  |
| 15 | -5.58 | 0.7 | 1.53048 / 55.72 | element 7, asphere |
| 16 | 8.187 | d16 | air | asphere |
| 17 | -5.217 | 1.26 | 1.6028 / 28.3 | element 8, asphere |
| 18 | -3.004 | 0.2 | air | asphere |
| 19 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 5 | 0 | 2.2366454E-05 | -2.6922616E-05 | 9.6549515E-06 | -8.7532631E-07 | 0 | 0 |
| 10 | 0 | -5.4674344E-03 | -2.2822274E-03 | 3.9814022E-04 | -3.3631805E-04 | 0 | 0 |
| 11 | 0 | -1.5494243E-02 | 4.7796762E-03 | -1.7300419E-03 | 1.0922749E-04 | 0 | 0 |
| 12 | 0 | -4.2224735E-02 | 1.7850083E-02 | -2.1172455E-03 | 3.15925E-04 | 0 | 0 |
| 13 | 0 | -2.6197753E-02 | 2.1131043E-02 | -4.0775413E-03 | 1.8781265E-03 | 0 | 0 |
| 15 | 0 | -5.8895103E-02 | 9.617658E-03 | 4.0498591E-03 | -8.6990107E-04 | 0 | 0 |
| 16 | 0 | -4.4606249E-02 | 1.3271668E-02 | -1.032875E-03 | 3.6356018E-05 | 0 | 0 |
| 17 | 0 | -7.705113E-03 | 1.53168E-03 | 6.5919947E-05 | -2.7466513E-05 | 0 | 0 |
| 18 | 0 | -4.2960861E-03 | 6.0861974E-03 | -1.5159029E-03 | 2.805052E-04 | -2.9982584E-05 | 1.3218726E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.498 | mm | 0.006 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 8.74 | mm | 0.035 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.497 | mm | 0.006 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 13.74 | mm | 0.055 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.497 | mm | 0.00687 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07529035-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf_2` (calculated 0.489356), `bf_3`
  (calculated 0.484201). A number in the table or the printed value may be misprinted, or it is
  rounded differently.
