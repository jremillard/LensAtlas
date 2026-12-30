# Focus detection optics for a camera

- lens: US7817912B2/embodiment-4
- source: US7817912B2
- example: Embodiment 4, table 4 in text.md
- type: relay
- elements: 4
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Focus detection optics of a reflex camera: condenser lens behind the picture plane of the camera
lens, two auxiliary lenses and one of the pair of separator lenses. By Hoya Corporation, from the
patent "Optical system of a focus detection apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 5 from surface 1.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/11 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.7 | 2 | 1.52538 / 56.3 | element 1, asphere |
| 2 | infinity | 15.5 | air |  |
| 3 | -4.2 | 2 | 1.58547 / 29.9 | element 2 |
| 4 | infinity | 1 | air |  |
| 5 | infinity | 2 | 1.57099 / 50.8 | element 3 |
| 6 | -5.162 | 0.1 | air |  |
| 7 | infinity | 1 | 1.52538 / 56.3 | element 4 |
| 8 | -2.4 | 4.57 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.5 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the image from the last surface | object at the printed distance | 4.57 | mm | 0.02 | printed | Embodiment 4, table 4 in text.md |
| magnification | magnification | object at the printed distance | -0.161 |  | 0.002 | printed | Embodiment 4, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the picture that the camera lens forms, in front of surface 1.
- The two separator lenses stand side by side, off the axis. The text does not give their distance
  from the axis, so the table is the system on the axis of one of them.
- The mask in front of the separator lenses is the stop. Surface 7 is used, the front face of the
  separator lens.
- The printed focal lengths of the single lenses (table 5) follow within 1.5 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
