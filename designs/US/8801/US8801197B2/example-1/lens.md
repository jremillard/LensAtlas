# Anamorphic projection lens, wide pictures from a narrower display, example 1

- lens: US8801197B2/example-1
- source: US8801197B2
- example: Table 1 in text.md
- type: anamorphic projection lens
- elements: 24
- surfaces: sphere, even asphere, cylinder
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens that stretches the picture sideways: a front group, a group of cylinder lenses that
act up and down only, and a rear group. Zoom lens. By Seiko Epson Corporation, from the patent
"Projection optical system and projector including the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 18.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | d9 | d12 | d15 | d17 | d18 | d26 | d44 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.8383 | 2840.092357 | 5.286930472 | 48.97923871 | 0.722452229 | 13.89756997 | 0.595681021 | 1.511257917 | 42.9345 |
| 2 | 40.3722 | 3994.64528 | 0 | 33.36126139 | 30.60718519 | 3.449306294 | -0.683404475 | 1.967707687 | 42.9345 |
| 3 | 51.8995 | 5152.581463 | 0 | 4.492916377 | 48.62576581 | 0.305841042 | -1.282593682 | 0.1 | 42.9345 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 60.6878 | 6.2267 | 1.492 / 57.2 | element 1, asphere |
| 2 | even asphere | 21.7795 | 19.3829 | air | asphere |
| 3 | sphere | -40.6068 | 1.2 | 1.785896 / 44.2026 | element 2 |
| 4 | sphere | 55.5965 | 4.0552 | air |  |
| 5 | sphere | 202.6616 | 13.6333 | 1.717362 / 29.5181 | element 3 |
| 6 | sphere | -32.4937 | 1.4677 | 1.743198 / 49.3394 | cemented, element 4 |
| 7 | sphere | -75.3029 | 16.8805 | air |  |
| 8 | sphere | 84.653 | 10.7368 | 1.72342 / 37.9556 | element 5 |
| 9 | sphere | -157.7136 | d9 | air |  |
| 10 | sphere | 58.8224 | 8.1137 | 1.84666 / 23.7779 | element 6 |
| 11 | sphere | 29.3801 | 14.4539 | 1.647689 / 33.7928 | cemented, element 7 |
| 12 | sphere | 58.8344 | d12 | air |  |
| 13 | sphere | 60.5068 | 1.1497 | 1.84666 / 23.7779 | element 8 |
| 14 | sphere | 37.0187 | 7.9419 | 1.496999 / 81.5459 | cemented, element 9 |
| 15 | sphere | -182.1591 | d15 | air |  |
| 16 | sphere | -60.5897 | 1.2 | 1.834807 / 42.7137 | element 10 |
| 17 | sphere | 222.4971 | d17 | air |  |
| 18 | sphere | infinity | d18 | air | stop |
| 19 | sphere | 48.7718 | 1.2 | 1.834807 / 42.7137 | element 11 |
| 20 | sphere | 35.4894 | 5.527 | 1.496999 / 81.5459 | cemented, element 12 |
| 21 | sphere | -34.8691 | 0.1 | air |  |
| 22 | sphere | -40.0566 | 1.2 | 1.834807 / 42.7137 | element 13 |
| 23 | sphere | 51.7369 | 7.7757 | 1.496999 / 81.5459 | cemented, element 14 |
| 24 | sphere | -20.1819 | 0.1 | air |  |
| 25 | sphere | -20.1794 | 1.2 | 1.785896 / 44.2026 | element 15 |
| 26 | sphere | -63.7376 | d26 | air |  |
| 27 | sphere | -89.096 | 2.3006 | 1.568832 / 56.3639 | element 16 |
| 28 | sphere | -52.9962 | 0.1 | air |  |
| 29 | sphere | -108.5017 | 3.7491 | 1.84666 / 23.7779 | element 17 |
| 30 | sphere | -39.1166 | 2 | air |  |
| 31 | cylinder | y: 59.8584, x: infinity | 7.0232 | 1.834807 / 42.7137 | element 18 |
| 32 | cylinder | y: -47.2095, x: infinity | 12.3597 | 1.698947 / 30.1279 | cemented, element 19 |
| 33 | cylinder | y: 62.1739, x: infinity | 1.6425 | air |  |
| 34 | cylinder | y: 268.7677, x: infinity | 2.0825 | 1.740769 / 27.7894 | element 20 |
| 35 | cylinder | y: -231.4787, x: infinity | 2.0251 | air |  |
| 36 | cylinder | y: -49.2548, x: infinity | 1.2 | 1.496999 / 81.5459 | element 21 |
| 37 | cylinder | y: 35.7788, x: infinity | 1.8595 | 1.84666 / 23.7779 | cemented, element 22 |
| 38 | cylinder | y: 44.0535, x: infinity | 9.1536 | air |  |
| 39 | even asphere | -20.1505 | 7.4381 | 1.492 / 57.2 | element 23, asphere |
| 40 | even asphere | -27.8825 | 0.1 | air | asphere |
| 41 | sphere | 285.7501 | 13.1748 | 1.496999 / 81.5459 | element 24 |
| 42 | sphere | -37.0021 | 0.1018 | air |  |
| 43 | sphere | infinity | 36 | 1.51633 / 64.142 |  |
| 44 | sphere | infinity | d44 | air |  |
| 45 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 2.437320446 | -1.5919E-05 | 3.1913E-08 | -4.1839E-11 | 3.0835E-14 | -9.5598E-18 |
| 2 | -0.985083801 | -1.8689E-05 | 4.0456E-08 | -4.0235E-11 | -9.5374E-15 | 4.8128E-17 |
| 39 | -1.47309997 | -1.4043E-05 | 1.9945E-08 | -4.1869E-12 | 2.5715E-14 | -7.2179E-17 |
| 40 | -3.63925733 | -1.3588E-05 | 3.618E-08 | -3.2607E-11 | 3.985E-14 | -3.0398E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | distance of the image from the last surface | position 1 | 42.9345 | mm | 0.2 | printed | Table 1 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 42.9345 | mm | 0.2 | printed | Table 1 in text.md |
| image_3 | distance of the image from the last surface | position 3 | 42.9345 | mm | 0.2 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Directions: y is up and down (radius R1 of the patent), x is sideways (R2). The lens table, the
  focal length and the expected values here are for y. By calculation the focal length is 28.8 mm in
  y and 21.4 mm in x, and the picture is enlarged 100 times in y and 135 times in x. (first
  position)
- The last space is the printed one plus the small space that the table prints behind "Image"
  (0.9345 mm). The calculated picture place agrees within 0.2 mm at all three positions.
- In the second state of the lens the cylinder group is taken out of the light; the patent prints no
  numbers for it.
- The negative space behind surface 18 is printed so: the stop then lies behind the next lens face.
- The patent gives no diameter for the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
