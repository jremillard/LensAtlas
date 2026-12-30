# Relay lens that steadies the picture, 1.26 times, f/2, table 3

- lens: US6069736A/table-3
- source: US6069736A
- example: Embodiment 2, Table 3 in text.md
- type: relay lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -102.6
- magnification: -1.265
- wavelength_um: 0.5876
- reading: AI

## Description

An attachment by Asahi (Pentax) between the lens and the body of a video camera. It takes the image
of the camera lens and forms it again, 1.26 times larger. One of its lens groups moves sideways and
so keeps the picture still when the camera shakes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 9.309 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.3162.
- Field: not given in the text.
- Image plane: the last thickness is the calculated image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.765 | 5 | 1.83481 / 42.7 | element 1 |
| 2 | -30 | 2.873 | air |  |
| 3 | 15.842 | 4.194 | 1.7725 / 49.6 | element 2 |
| 4 | -60.915 | 1.1 | 1.6398 / 34.5 | element 3 |
| 5 | 11.218 | 6.398 | air |  |
| 6 | -8.402 | 2.441 | 1.71736 / 29.5 | element 4 |
| 7 | -844.136 | 6.418 | 1.618 / 63.4 | element 5 |
| 8 | -13.682 | 1 | air |  |
| 9 | -272.821 | 4.345 | 1.804 / 46.6 | element 6 |
| 10 | -27.855 | 1 | air |  |
| 11 | infinity | 0 | air | stop |
| 12 | 30.808 | 7.85 | 1.7725 / 49.6 | element 7 |
| 13 | 209.807 | 15.658 | air |  |
| 14 | -28.609 | 4.3 | 1.84666 / 23.8 | element 8 |
| 15 | 25.243 | 8.252 | air |  |
| 16 | 129.244 | 7.2 | 1.618 / 63.4 | element 9 |
| 17 | -23.629 | 0.761 | air |  |
| 18 | 26.758 | 7.4 | 1.713 / 53.9 | element 10 |
| 19 | 202.322 | 0 | air |  |
| 20 | infinity | 3.5 | 1.51633 / 64.1 | element 11 |
| 21 | infinity | 20.58015 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -102.6 | mm | 0.41 | printed | Embodiment 2, Table 3 in text.md |
| magnification | magnification |  | -1.265 |  | 0.005 | printed | Table 3 in text.md |
| image | distance of the image from the last surface |  | 20.58 | mm | 0.03 | printed | fB of Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the image formed by the camera lens (Table 1). Its distance is not printed; 9.309 mm
  gives the printed magnification, and then the printed image distance fB follows too.
- Aperture: the printed F-number 2 on the image side is a numerical aperture of 0.25; divided by the
  magnification it is 0.3162 on the object side.
- The table was read by an AI from the text of the patent and traced before it was taken.
