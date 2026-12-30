# Zoom lens for near objects at a fixed distance, 18 elements, magnification -0.025 to -0.12, f/3.6 to 4.5

- lens: US5978150A/embodiment-19
- source: US5978150A
- example: Embodiment 19, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon for an object at a fixed distance of about 0.7 m, with a constant distance from
the object to the image. Five groups of positive, negative, positive, negative and positive power. A
flat filter stands in front. 18 elements, all surfaces spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 18.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | magnification | d7 | d12 | d17 | d18 | d24 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | not given | 790.0861 | -0.025 | 8.33469 | 44.44477 | 1.47689 | 1.15604 | 5.51057 | 50.3843 |
| 2 | not given | 794.0861 | -0.12 | 23.92179 | 12.90847 | 17.41609 | 5.29134 | 1.37477 | 50.3843 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.516800 / 64.10 | filter |
| 2 | infinity | 2 | air |  |
| 3 | 110.9804 | 1.5 | 1.805182 / 25.35 | element 1 |
| 4 | 41.1963 | 6.9 | 1.623741 / 47.10 | element 2 |
| 5 | -182.4525 | 0.2 | air |  |
| 6 | 43.3991 | 4.6 | 1.658440 / 50.84 | element 3 |
| 7 | 136.6342 | d7 | air |  |
| 8 | 1286.423 | 1 | 1.787971 / 47.47 | element 4 |
| 9 | 22.9487 | 4.5 | air |  |
| 10 | 45.5627 | 4.8 | 1.860741 / 23.10 | element 5 |
| 11 | -491.2425 | 1 | 1.840421 / 43.35 | element 6 |
| 12 | 22.0868 | d12 | air |  |
| 13 | 29.6102 | 4 | 1.497820 / 82.52 | element 7 |
| 14 | -21.7362 | 1 | 1.805182 / 25.35 | element 8 |
| 15 | -28.5963 | 0.2 | air |  |
| 16 | 66.569 | 1.5 | 1.497820 / 82.52 | element 9 |
| 17 | 116.2056 | d17 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | -182.788 | 2.7 | 1.805182 / 25.35 | element 10 |
| 20 | -15.7572 | 1 | 1.620409 / 60.14 | element 11 |
| 21 | 69.8292 | 3.5 | air |  |
| 22 | -14.4756 | 1 | 1.744429 / 49.52 | element 12 |
| 23 | 21.5904 | 3.2 | 1.795040 / 28.56 | element 13 |
| 24 | 112.5463 | d24 | air |  |
| 25 | -38.3582 | 2.1 | 1.796681 / 45.37 | element 14 |
| 26 | -30.5562 | 0.2 | air |  |
| 27 | -81.3514 | 1 | 1.805182 / 25.35 | element 15 |
| 28 | 25.0636 | 6 | 1.497820 / 82.52 | element 16 |
| 29 | -29.7894 | 0.2 | air |  |
| 30 | 58.0745 | 3.9 | 1.497820 / 82.52 | element 17 |
| 31 | -85.9937 | 0.2 | air |  |
| 32 | 58.5071 | 5 | 1.497820 / 82.52 | element 18 |
| 33 | -34.699 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | back focal distance | position 1 | 50.3843 | mm | 0.101 | printed | Table 19 in text.md |
| bf_2 | back focal distance | position 2 | 50.3843 | mm | 0.101 | printed | Table 19 in text.md |
| magnification_1 | magnification | position 1 | -0.025 | 1 | 0.0001 | printed | Table 19 in text.md |
| magnification_2 | magnification | position 2 | -0.12 | 1 | 0.00048 | printed | Table 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 182.7880 for the radius of surface 19. It is -182.7880: only then the printed
  focal length of the fourth group follows (-17).
- The object distance is printed as 790.0861 at the first and 794.0861 at the second position.  Both
  are kept: the image distance and the magnification fit to 0.4 percent with either number.
- The printed focal lengths of the five groups and the printed magnifications prove the table: all
  follow to about four digits.
- The patent also prints F/3.6 to 4.5 and numerical apertures of 0.14 to 0.11 at the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
