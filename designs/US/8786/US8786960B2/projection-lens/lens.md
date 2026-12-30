# Wide-angle projection lens with an intermediate image

- lens: US8786960B2/projection-lens
- source: US8786960B2
- example: Tables 2 and 3 in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -4.15
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for a mirror chip of 0.65 inch with a real image between its two groups, 17
elements, picture angle above 120 degrees. By Qisda Corporation, from the patent "Projection
apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 29.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: image heights up to 8.255.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.06606 | 5.272504 | 1.68958 / 56.7979 | element L13, element 1 |
| 2 | 21.30475 | 8.367978 | air |  |
| 3 | 31.26146 | 5.948414 | 1.525279 / 55.9508 | element L11, element 2, asphere |
| 4 | 4.786218 | 13.76557 | air | asphere |
| 5 | -21.69245 | 7.906239 | 1.832965 / 37.303 | element L14, element 3 |
| 6 | -21.53599 | 0.1 | air |  |
| 7 | 13.91317 | 3.177834 | 1.775537 / 40.4331 | element L15, element 4 |
| 8 | 40.85748 | 4.47584 | air |  |
| 9 | 42.27139 | 4.368551 | 1.67094 / 57.9395 | element L16, element 5 |
| 10 | -30.91106 | 1.5127097 | air |  |
| 11 | -12.24696 | 0.9066472 | 1.822245 / 24.4584 | element L17, element 6 |
| 12 | 9.536797 | 0 | air |  |
| 13 | 9.536797 | 6.546637 | 1.619947 / 61.0037 | element L18, element 7 |
| 14 | -10.67999 | 0.722571 | air |  |
| 15 | 18.43627 | 3.557267 | 1.525279 / 55.9508 | element L12, element 8, asphere |
| 16 | 90.93849 | 4.411336 | air | asphere |
| 17 | 55.93953 | 6.356561 | 1.587741 / 62.6511 | element L19, element 9 |
| 18 | -24.6997 | 37.074038 | air |  |
| 19 | -129.7242 | 8.71868 | 1.729012 / 54.6909 | element L22, element 10 |
| 20 | -28.94021 | 2.42097 | air |  |
| 21 | -23.69624 | 9.86332 | 1.525279 / 55.9508 | element L21 (plastic), element 11, asphere |
| 22 | -27.87469 | 7.582576 | air | asphere |
| 23 | 131.1792 | 5.283994 | 1.729005 / 54.6986 | element L23, element 12 |
| 24 | -67.72005 | 22.16469 | air |  |
| 25 | 19.61797 | 4.477494 | 1.739269 / 52.001 | element L24, element 13 |
| 26 | -24.64388 | 0 | air |  |
| 27 | -24.64388 | 0.65 | 1.764658 / 28.4861 | element L25, element 14 |
| 28 | 12.0476 | 2.370708 | air |  |
| 29 | infinity | 16.06013 | air | stop |
| 30 | 125.8047 | 4.929989 | 1.72901 / 54.6971 | element L26, element 15 |
| 31 | -22.14781 | 0 | air |  |
| 32 | -22.14781 | 0.65 | 1.571647 / 41.8053 | element L27, element 16 |
| 33 | 43.51427 | 1.484429 | air |  |
| 34 | 72.23517 | 5.872331 | 1.834 / 37.2 | element L28, element 17 |
| 35 | -29.12338 | 24.6708 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.869414 | -5.6766135E-6 | 6.710797E-9 | 4.5219246E-11 | -9.3797E-14 |
| 4 | -0.874398 | 3.671089E-5 | -6.0716621E-7 | 7.4490543E-9 | 6.54644E-11 |
| 15 | 0 | -3.5239971E-5 | 7.3037958E-8 | -1.3421778E-9 | 4.3058E-11 |
| 16 | 78.14662 | 0.00019375612 | -3.5658397E-7 | -3.8031775E-9 | 3.2154E-11 |
| 21 | 0 | -5.9692402E-6 | 1.6985499E-8 | -4.2691401E-12 | 5.58868E-15 |
| 22 | 0 | 7.4073972E-7 | 1.0413515E-8 | 5.5746464E-13 | -5.64818E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | -4.15 | mm | 0.021 | printed | Tables 2 and 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is the half diagonal of the 0.65 inch chip.
- The table prints 5.2 mm behind the last lens and ends there; the prism and the cover glass of the
  chip are missing. The image is the calculated focus in air. The table and this focus make 236.9
  mm; the text says about 240 mm.
- The patent prints the focal length 4.15 mm without a sign. Because of the intermediate image it is
  negative by calculation (-4.148 mm).
- The distance to the image is not printed. It is the calculated focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
