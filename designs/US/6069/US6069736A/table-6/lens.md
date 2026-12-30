# Relay lens that steadies the picture, 1.26 times, f/2, table 6

- lens: US6069736A/table-6
- source: US6069736A
- example: Embodiment 5, Table 6 in text.md
- type: relay lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -48.19
- magnification: -1.257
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

- Object at a distance of 11.315 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.3142.
- Field: not given in the text.
- Image plane: the last thickness is the calculated image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -127.164 | 5 | 1.83481 / 42.7 | element 1 |
| 2 | -17.929 | 1.35 | air |  |
| 3 | 17.608 | 6.84 | 1.6968 / 55.5 | element 2 |
| 4 | -17.608 | 4 | 1.6398 / 34.5 | element 3 |
| 5 | 11.97 | 6 | air |  |
| 6 | -8.19 | 3 | 1.68893 / 31.1 | element 4 |
| 7 | 260 | 5.7 | 1.618 / 63.4 | element 5 |
| 8 | -14.12 | 5.42 | air |  |
| 9 | -139.993 | 3.63 | 1.804 / 46.6 | element 6 |
| 10 | -28.608 | 0.5 | air |  |
| 11 | infinity | 10 | air | stop |
| 12 | 117 | 5 | 1.48749 / 70.2 | element 7 |
| 13 | -28.36 | 1.5 | 1.56883 / 56.3 | element 8 |
| 14 | -65.867 | 5.06 | air |  |
| 15 | 14.12 | 6.5 | 1.618 / 63.4 | element 9 |
| 16 | 25.647 | 3 | 1.53172 / 48.9 | element 10 |
| 17 | 9.2 | 8.04 | air |  |
| 18 | -11.05 | 4 | 1.69895 / 30.1 | element 11 |
| 19 | 43.733 | 5.7 | 1.618 / 63.4 | element 12 |
| 20 | -17.179 | 0.1 | air |  |
| 21 | 46.58 | 4.29 | 1.83481 / 42.7 | element 13 |
| 22 | -46.58 | 0 | air |  |
| 23 | infinity | 3.5 | 1.51633 / 64.1 | element 14 |
| 24 | infinity | 24.35826 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -48.19 | mm | 0.193 | printed | Embodiment 5, Table 6 in text.md |
| magnification | magnification |  | -1.257 |  | 0.005 | printed | Table 6 in text.md |
| image | distance of the image from the last surface |  | 24.34 | mm | 0.03 | printed | fB of Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the image formed by the camera lens (Table 1). Its distance is not printed; 11.315
  mm gives the printed magnification, and then the printed image distance fB follows too.
- Aperture: the printed F-number 2 on the image side is a numerical aperture of 0.25; divided by the
  magnification it is 0.3142 on the object side.
- The table was read by an AI from the text of the patent and traced before it was taken.
