# Wide-angle zoom lens with gradient glass, first group negative, example 2

- lens: US4907866A/example-2
- source: US4907866A
- example: Example 2
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera that starts at a wide angle. The front group is negative, the next
one positive, and their distance shrinks for long focal lengths. Two lenses are made of gradient
glass, whose index changes with the distance from the axis or along it. This saves lenses. The table
is scaled to a focal length of 100 at the wide end. From Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d21 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 4.5 | 23 | 61.515 | 15.097 | 3.628 | 76.5164 |
| 2 | 150 | 4.5 | not given | 21.617 | 8.218 | 18.827 | 103.78 |
| 3 | 195 | 4.5 | 12.3 | 2.328 | 4.888 | 31.373 | 126.287 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.851 | 4.31 | 1.83400/37.2 |  |
| 2 | 53.473 | 15.72 | air |  |
| 3 | -346.32 | 2.94 | 1.62280/57.0 |  |
| 4 | 352.665 | 4.55 | air |  |
| 5 | 83.175 | 6.86 | 1.80518/25.4 |  |
| 6 | 181.04 | d6 | air |  |
| 7 | 72.542 | 9.39 | gradient 1 |  |
| 8 | -356.984 | 0.2 | air |  |
| 9 | 76.167 | 5.88 | 1.49831/65.0 |  |
| 10 | 273.898 | 9.71 | air |  |
| 11 | 190.622 | 3.73 | 1.84666/23.9 |  |
| 12 | 46.571 | 8.24 | air |  |
| 13 | infinity | 3.53 | air | stop |
| 14 | 417.367 | 7.84 | gradient 2 |  |
| 15 | -81.444 | d15 | air |  |
| 16 | -3493.888 | 4.71 | 1.60562/43.7 |  |
| 17 | -73.601 | 2.53 | air |  |
| 18 | -80.767 | 2.75 | 1.62041/60.3 |  |
| 19 | 36.911 | 2.33 | air |  |
| 20 | 42.473 | 4.71 | 1.67000/57.4 |  |
| 21 | 148.808 | d21 | air |  |
| 22 | infinity | d22 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.755 |
| 1 | 0.5876 | N01 | -2.18362E-02 |
| 1 | 0.5876 | N02 | -5.31731E-05 |
| 1 | 0.4358 | N00 | 1.77296 |
| 1 | 0.4358 | N01 | -2.27914E-02 |
| 1 | 0.4358 | N02 | -3.44476E-05 |
| 2 | 0.5876 | N00 | 1.67 |
| 2 | 0.5876 | N01 | -1.05404E-02 |
| 2 | 0.5876 | N02 | -3.12351E-05 |
| 2 | 0.4358 | N00 | 1.68449 |
| 2 | 0.4358 | N01 | -1.09583E-02 |
| 2 | 0.4358 | N02 | -1.36816E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 150 | mm | 0.5 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 195 | mm | 0.5 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 22 is a second stop that moves and cuts off stray light.
- Lengths are for a focal length of 100 at the short end, as in the patent.
- For the lens graded along the axis the distance counts from its front vertex, as in the patent.
- The table prints N2 of the first gradient at 587.6 nm as -5.31731 x 10^-15. With it the focal
  lengths are 0.25 to 0.36 % too short. With 10^-5, the power of the g line, they are right within
  0.02 %, so this is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
