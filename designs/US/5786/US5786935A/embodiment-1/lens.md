# Door viewer lens, 2 elements, 23.8 mm

- lens: US5786935A/embodiment-1
- source: US5786935A
- example: Table 1 in text.md
- type: other lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 23.82
- magnification: 0.049
- wavelength_um: 0.5876
- reading: AI

## Description

The lens of a door viewer by Asahi Kogaku that throws a picture on a ground glass, so that it can be
seen from a distance. Two Dove prisms in front of it turn the picture upright.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 497.5 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number 3.62 (effective, vertical; 1.59 horizontal, both from the Dove prisms).
- Half field: 35 degrees. This is the vertical one.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6 | 1.51633 / 64.1 | element 1 |
| 2 | -14.3 | 16 | air |  |
| 3 | 40 | 13 | 1.51633 / 64.1 | element 2 |
| 4 | -80 | 2.73 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.82 | mm | 0.0953 | printed | Table 1 in text.md |
| bf | paraxial image from the last surface |  | 2.73 | mm | 0.03 | printed | Table 1 in text.md |
| m | magnification |  | -0.049 |  | 0.000294 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two Dove prisms in front of the lens are not in the table of the patent and are left out here.
- The object distance was calculated from the printed magnification. The printed back focus belongs
  to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
