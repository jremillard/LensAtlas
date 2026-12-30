# Zoom condenser of an endoscope light source, 4 elements, 20 to 30 mm

- lens: US5143435A/embodiment-3
- source: US5143435A
- example: Embodiment 3
- type: illumination optics
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 20 to 30
- wavelength_um: 0.5876
- reading: AI

## Description

The lens in an endoscope's light source that focuses the parallel light of the lamp onto the end of
the glass fiber bundle, by Olympus. Two lenses move to change the focal length, so that the cone of
light can be matched to thin or thick bundles. Two of the surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 24.6.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | d4 | d6 | d8 |
|---|---|---|---|---|
| 1 | 20 | 7.7625 | 2.5524 | 4.96 |
| 2 | 30 | 1 | 11.855 | 2.42 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 21 | 1.52307 / 58.49 | element 1, asphere |
| 2 | -35.806 | 19.3 | air |  |
| 3 | 21.742 | 8 | 1.52307 / 58.49 | element 2 |
| 4 | infinity | d4 | air | asphere |
| 5 | -31.2562 | 5 | 1.78472 / 25.71 | element 3 |
| 6 | -10.5834 | d6 | air |  |
| 7 | 13.848 | 5 | 1.76182 / 26.55 | element 4 |
| 8 | -22.0023 | d8 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 3.0397E-02 | -4.4557E-07 | -8.1291E-09 | -1.1544E-10 | 7.086E-14 | 8.9393E-17 |
| 4 | -1 | -8.5489E-02 | 1.9031E-04 | 1.299E-06 | 2.5445E-08 | -1.7768E-09 | -2.4388E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20 | mm | 0.08 | printed | data of embodiment 3 |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | data of embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is a picture of the lamp between the second and the third lens, so the final picture is
  upright and the traced focal length is negative. The patent gives its size.
- The last distance is the one to the end of the fiber bundle. It is not in exact focus there: near
  the axis the light meets up to 0.1 mm before it.
- Field: the lamp is 65 mm in front of the first surface. Its mirror sends out nearly parallel light
  24.6 mm wide (D_0).
- The patent text gives no formula for the letters B, E, F, G, H, I and P. They are read as the
  terms with the powers 2, 4, 6, 8, 10 and 12, and P as 1 + K. The B terms are proven: only with
  them do the focal lengths come out, within 0.01 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
