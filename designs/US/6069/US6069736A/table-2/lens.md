# Relay lens that steadies the picture, 1.25 times, f/2, table 2

- lens: US6069736A/table-2
- source: US6069736A
- example: Embodiment 1, Table 2 in text.md
- type: relay lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -46.53
- magnification: -1.25
- wavelength_um: 0.5876
- reading: AI

## Description

An attachment by Asahi (Pentax) between the lens and the body of a video camera. It takes the image
of the camera lens and forms it again, 1.25 times larger. One of its lens groups moves sideways and
so keeps the picture still when the camera shakes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 17.999 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.3125.
- Field: not given in the text.
- Image plane: the last thickness is the calculated image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -83.104 | 6 | 1.7725 / 49.6 | element 1 |
| 2 | -22.421 | 1.685 | air |  |
| 3 | 18.093 | 5.828 | 1.713 / 53.9 | element 2 |
| 4 | -96.384 | 4.38 | air |  |
| 5 | -25.186 | 3.5 | 1.84666 / 23.8 | element 3 |
| 6 | 18.778 | 14.307 | air |  |
| 7 | -188.045 | 6.3 | 1.734 / 51.5 | element 4 |
| 8 | -26.489 | 2 | air |  |
| 9 | 33.111 | 7.875 | 1.734 / 51.5 | element 5 |
| 10 | 235.056 | 17.884 | air |  |
| 11 | -23.472 | 4.375 | 1.84666 / 23.8 | element 6 |
| 12 | 31.483 | 5.475 | air |  |
| 13 | 120.48 | 7.285 | 1.713 / 53.9 | element 7 |
| 14 | -22.616 | 2.106 | air |  |
| 15 | 28.026 | 7.5 | 1.7725 / 49.6 | element 8 |
| 16 | 103.88 | 5 | air |  |
| 17 | infinity | 3.5 | 1.51633 / 64.1 | element 9 |
| 18 | infinity | 15.18996 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -46.53 | mm | 0.186 | printed | Embodiment 1, Table 2 in text.md |
| magnification | magnification |  | -1.25 |  | 0.005 | printed | Table 2 in text.md |
| image | distance of the image from the last surface |  | 15.19 | mm | 0.03 | printed | fB of Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the image formed by the camera lens (Table 1). Its distance is not printed; 17.999
  mm gives the printed magnification, and then the printed image distance fB follows too.
- Aperture: the printed F-number 2 on the image side is a numerical aperture of 0.25; divided by the
  magnification it is 0.3125 on the object side.
- The table was read by an AI from the text of the patent and traced before it was taken.
