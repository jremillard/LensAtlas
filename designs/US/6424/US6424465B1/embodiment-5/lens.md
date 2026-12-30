# Converter lens, 15 elements, 26.266 to 45.406 mm

- lens: US6424465B1/embodiment-5
- source: US6424465B1
- example: Embodiment 5 in text.md
- type: converter lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 26.266 to 45.406
- wavelength_um: 0.5876
- reading: AI

## Description

A front tele-converter by Nikon with the zoom lens of a compact camera behind it, from the patent
"Front tele-converter, and front tele-converter having vibration-reduction function". Surfaces 1 to
10 are the converter; its rear group moves sideways against vibrations. The zoom lens alone has a
focal length of 13.568 to 23.38 mm; with the converter it is 26.266 to 45.406 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d10 | d16 | d26 | d32 |
|---|---|---|---|---|---|
| 1 | 45.406 | 3.035 | 3.01286 | 20.53954 | 1.2399 |
| 2 | 26.266 | 8.14178 | 9.71541 | 8.73021 | 1.2399 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.79699 | 2.6 | 1.80518 / 25.43 | element 1 |
| 2 | 42.11701 | 13.5 | 1.51633 | element 2 |
| 3 | -114.65443 | 0.2 | air |  |
| 4 | 25.67161 | 8 | 1.51633 | element 3 |
| 5 | 33.28349 | 14.5 | air |  |
| 6 | 444.21147 | 4 | 1.72825 | element 4 |
| 7 | -29.88084 | 1.5 | 1.7432 | element 5 |
| 8 | 33.15908 | 3.5 | air |  |
| 9 | -80 | 2 | 1.56384 | element 6 |
| 10 | 460.66932 | d10 | air |  |
| 11 | 24.48279 | 1.3 | 1.804 / 46.58 | element 7 |
| 12 | 9.03807 | 2.75 | air |  |
| 13 | -64.22243 | 1.1 | 1.62041 / 60.29 | element 8 |
| 14 | 16.64281 | 0.6 | air |  |
| 15 | 13.25307 | 2.5 | 1.84666 / 23.78 | element 9 |
| 16 | 31.08525 | d16 | air |  |
| 17 | infinity | 1 | air | stop |
| 18 | 25.87268 | 2.2 | 1.804 / 46.58 | element 10 |
| 19 | -53.10268 | 0.2 | air |  |
| 20 | 10.85583 | 3.9 | 1.6393 / 44.89 | element 11 |
| 21 | -16.3258 | 4 | 1.7847 / 26.3 | element 12 |
| 22 | 8.29724 | 0.9 | air |  |
| 23 | 104.53267 | 1.95 | 1.48749 / 70.24 | element 13 |
| 24 | -30.45893 | 4.45 | air |  |
| 25 | 16.98763 | 2.25 | 1.8044 / 39.59 | element 14 |
| 26 | 41.3698 | d26 | air |  |
| 27 | 132.1518 | 2.5 | 1.60602 / 57.44 | element 15 |
| 28 | -36.47286 | 1 | air | asphere |
| 29 | infinity | 2.59 | 1.5168 / 64.1 | filter |
| 30 | infinity | 1.5 | air |  |
| 31 | infinity | 0.75 | 1.5168 / 64.1 | filter |
| 32 | infinity | d32 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 28 | 0 | 1.6106E-04 | 1.1671E-06 | -3.7998E-08 | 4.248E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.406 | mm | 0.182 | printed | Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.2399 | mm | 0.272436 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 26.266 | mm | 0.105 | printed | Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.2399 | mm | 0.157596 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the index at the d and at the g line. The Abbe numbers here are those which
  table 1 of the same patent prints for the same glasses; the patent has none for the glasses of the
  converter that table 1 does not use.
- The table was read by an AI from the text of the patent and traced before it was taken.
