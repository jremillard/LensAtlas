# Relay lens that steadies the picture, 1.27 times, f/2, table 4

- lens: US6069736A/embodiment-3
- source: US6069736A
- example: Embodiment 3, Table 4 in text.md
- type: relay lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -53.66
- magnification: -1.27
- wavelength_um: 0.5876
- reading: AI

## Description

An attachment by Asahi (Pentax) between the lens and the body of a video camera. It takes the image
of the camera lens and forms it again, 1.27 times larger. One of its lens groups moves sideways and
so keeps the picture still when the camera shakes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 11.183 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.3175.
- Field: not given in the text.
- Image plane: the last thickness is the calculated image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -262.604 | 5 | 1.83481 / 42.7 | element 1 |
| 2 | -18.282 | 1.376 | air |  |
| 3 | 20.743 | 7.66 | 1.6968 / 55.5 | element 2 |
| 4 | -14.308 | 3.987 | 1.6398 / 34.5 | element 3 |
| 5 | 13.256 | 5.449 | air |  |
| 6 | -8.174 | 2.784 | 1.68893 / 31.1 | element 4 |
| 7 | 335.476 | 7.468 | 1.618 / 63.4 | element 5 |
| 8 | -15.05 | 2.818 | air |  |
| 9 | -189.757 | 3.779 | 1.804 / 46.6 | element 6 |
| 10 | -29.93 | 0.5 | air |  |
| 11 | infinity | 10 | air | stop |
| 12 | 100 | 2.6 | 1.48749 / 70.2 | element 7 |
| 13 | -100 | 6.843 | air |  |
| 14 | 14.208 | 7 | 1.618 / 63.4 | element 8 |
| 15 | 18.989 | 3 | 1.53172 / 48.9 | element 9 |
| 16 | 9.251 | 5.872 | air |  |
| 17 | -12.15 | 6 | 1.69895 / 30.1 | element 10 |
| 18 | 26.622 | 5.888 | 1.618 / 63.4 | element 11 |
| 19 | -18.921 | 1.678 | air |  |
| 20 | 35.122 | 4.339 | 1.83481 / 42.7 | element 12 |
| 21 | -80.998 | 0 | air |  |
| 22 | infinity | 3.5 | 1.51633 / 64.1 | element 13 |
| 23 | infinity | 25.08165 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -53.66 | mm | 0.215 | printed | Embodiment 3, Table 4 in text.md |
| magnification | magnification |  | -1.27 |  | 0.005 | printed | Table 4 in text.md |
| image | distance of the image from the last surface |  | 25.07 | mm | 0.03 | printed | fB of Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the image formed by the camera lens (Table 1). Its distance is not printed; 11.183
  mm gives the printed magnification, and then the printed image distance fB follows too.
- Aperture: the printed F-number 2 on the image side is a numerical aperture of 0.25; divided by the
  magnification it is 0.3175 on the object side.
- The table was read by an AI from the text of the patent and traced before it was taken.
