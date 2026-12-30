# Zoom lens, 11 elements, 22.9 to 52.88 mm, f/3.9 to 5.9

- lens: US7151636B2/embodiment-4
- source: US7151636B2
- example: Numerical embodiment 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.9 to 52.88
- f_number: 3.9 to 5.9
- half_field_deg: 43.4 to 22.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system". It has 11 elements and 1
aspheric surface. The focal length is 22.9 to 52.88 mm at f/3.9 to 5.9, with a half field of 43.4 to
22.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d17 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 22.9 | 3.9 | 43.4 | 26.27 | 0 | 1.8 | 37.74952 |
| 2 | 35.05 | not given | not given | 10.86 | 4.13 | 7.88 | 37.74026 |
| 3 | 52.88 | 5.9 | 22.25 | 1.07 | 10.2 | 16.8 | 37.70327 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.615 | 1.44 | 1.8061 / 40.9 | element 1 |
| 2 | 15.544 | 0.54 | 1.59629 / 13.9 | element 2 |
| 3 | 16.027 | 7.39 | air |  |
| 4 | 165.372 | 1.2 | 1.71999 / 50.2 | element 3 |
| 5 | 21.58 | 0.09 | 1.51282 / 50.9 | element 4 |
| 6 | 18.642 | 2.62 | air | asphere |
| 7 | 24.45 | 4.3 | 1.74077 / 27.8 | element 5 |
| 8 | 152.272 | d8 | air |  |
| 9 | 25.619 | 2.6 | 1.51742 / 52.4 | element 6 |
| 10 | -62.378 | 0.6 | air |  |
| 11 | infinity | 0.6 | air | stop |
| 12 | 20.136 | 3.5 | 1.51742 / 52.4 | element 7 |
| 13 | -177.115 | 0.43 | air |  |
| 14 | -37.539 | 7.5 | 1.72825 / 28.5 | element 8 |
| 15 | 17.433 | 1.93 | air |  |
| 16 | 58.669 | 2.5 | 1.57099 / 50.8 | element 9 |
| 17 | -21.352 | d17 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | -36.137 | 1 | 1.71999 / 50.2 | element 10 |
| 20 | 70.937 | 0.63 | air |  |
| 21 | 236.02 | 3.4 | 1.713 / 53.9 | element 11 |
| 22 | -29.793 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -2.238197E-05 | -1.062584E-07 | 3.098938E-10 | -1.455066E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.9 | mm | 0.0916 | printed | Numerical embodiment 4 in text.md |
| f_2 | focal length | position 2 | 35.05 | mm | 0.14 | printed | Numerical embodiment 4 in text.md |
| f_3 | focal length | position 3 | 52.88 | mm | 0.212 | printed | Numerical embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The layers of index 1.57 to 1.60 with an Abbe number near 13 are a resin with tiny ITO particles
  (indium tin oxide), which corrects the color.
- The table was read by an AI from the text of the patent and traced before it was taken.
