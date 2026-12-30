# Tenfold zoom lens, f = 1 to 10 mm (scaled)

- lens: US7092169B1/example-1
- source: US7092169B1
- example: Numerical Example 1
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- wavelength_um: 0.5876
- reading: AI

## Description

A tenfold zoom lens by Asia Optical of Taiwan for a digital camera. Four groups: positive and fixed,
negative for the zoom, positive, positive. Three surfaces are aspheric and made of a thin plastic
layer on glass. All lengths are scaled to the shortest focal length 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | D1 | D2 | D3 | D4 |
|---|---|---|---|---|---|
| 1 | 1 | 0.306 | 4.0967 | 1.7992 | 1.5444 |
| 2 | 4.4 | 2.637 | 1.3752 | 0.1945 | 3.1478 |
| 3 | 10 | 3.8624 | 0.5093 | 0.1657 | 3.1857 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.532 | 0.204 | 1.7552 / 27.5 | FD4 |
| 2 | 4.092 | 0.848 | 1.6968 / 55.5 | LAC14 |
| 3 | 51.746 | 0.025 | air |  |
| 4 | 4.793 | 0.548 | 1.6968 / 55.5 | LAC14 |
| 5 | 12.705 | D1 | air |  |
| 6 | -29.608 | 0.132 | 1.58913 / 61.2 | BACD5, asphere |
| 7 | 0.938 | 0.695 | air |  |
| 8 | -8.802 | 0.119 | 1.58913 / 61.2 | BACD5 |
| 9 | 1.422 | 0.424 | 1.78472 / 25.7 | FD110 |
| 10 | 16.002 | 0.005 | 1.52 / 52 | HB |
| 11 | 3.383 | D2 | air | asphere |
| 12 | infinity | 0.102 | air | stop |
| 13 | 2.767 | 0.339 | 1.58913 / 61.2 | BACD5 |
| 14 | -1.357 | 0.119 | 1.70154 / 41.2 | BAFD7 |
| 15 | -7.846 | D3 | air |  |
| 16 | 4.982 | 0.005 | 1.52 / 52 | HB, asphere |
| 17 | 5.177 | 0.373 | 1.62041 / 60.3 | BACD16 |
| 18 | -3.995 | 0.036 | air |  |
| 19 | 1.359 | 0.39 | 1.6516 / 58.5 | LAC7 |
| 20 | 336.4 | 0.119 | 1.6727 / 32.2 | FD5 |
| 21 | 0.953 | D4 | air |  |
| 22 | -17.554 | 0.305 | 1.48749 / 70.4 | FC5 |
| 23 | -2.492 | 0.104 | air |  |
| 24 | infinity | 0.17 | 1.5168 / 64.2 | BSC7 |
| 25 | infinity | 0.2534646 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -6.49387E-03 | 1.26541E-02 | -5.49496E-03 | 9.7763E-04 |
| 11 | 0 | -6.16536E-02 | -2.16113E-02 | -4.76662E-03 | -2.38882E-02 |
| 16 | 0 | -1.46421E-02 | -7.99711E-03 | -1.55952E-03 | 1.17097E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | table of D1 to D4 |
| f_2 | focal length | position 2 | 4.4 | mm | 0.0176 | printed | table of D1 to D4 |
| f_3 | focal length | position 3 | 10 | mm | 0.04 | printed | table of D1 to D4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives glass names without numbers. The indexes are those of the Hoya glasses for the d
  line.
- HB stands for a thin layer of plastic that is molded on the glass and carries the aspheric
  surface. Its index is not printed. With 1.52, a common value for such plastic, the three focal
  lengths are 0.999, 4.399 and 10.003 and the image stays in place within 0.03. With 1.50 or 1.55
  they are up to 0.6 percent off. The Abbe number 52 is a guess.
- Example 2 is left out: its table gives focal lengths that are 6 to 13 percent too long, and no
  single misprint explains it.
- The table was read by an AI from the text of the patent and traced before it was taken.
