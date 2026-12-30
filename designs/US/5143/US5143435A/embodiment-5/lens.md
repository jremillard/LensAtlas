# Zoom condenser of an endoscope light source, 6 elements, 20 to 30 mm

- lens: US5143435A/embodiment-5
- source: US5143435A
- example: Embodiment 5
- type: illumination optics
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 20 to 30
- wavelength_um: 0.5876
- reading: AI

## Description

The lens in an endoscope's light source that focuses the parallel light of the lamp onto the end of
the glass fiber bundle, by Olympus. A negative lens inside moves to change the focal length, so that
the cone of light can be matched to thin or thick bundles. Two of the surfaces are aspheric.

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

| position | focal length | d6 | d8 |
|---|---|---|---|
| 1 | 20 | 2.5368 | 6.7563 |
| 2 | 30 | 8.756 | 0.537 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 21 | 1.52307 / 58.49 | element 1, asphere |
| 2 | -35.806 | 23.2462 | air |  |
| 3 | -87.752 | 8.5 | 1.78472 / 25.71 | element 2 |
| 4 | -12.9631 | 0.5 | air |  |
| 5 | 25.5117 | 5 | 1.78472 / 25.71 | element 3 |
| 6 | -72.7837 | d6 | air |  |
| 7 | -17.8771 | 2 | 1.78472 / 25.71 | element 4 |
| 8 | 37.4876 | d8 | air |  |
| 9 | 23.9643 | 7 | 1.78472 / 25.71 | element 5 |
| 10 | -45.5117 | 0.1 | air |  |
| 11 | 14.3629 | 6 | 1.78472 / 25.71 | element 6, asphere |
| 12 | -231.506 | 9.44 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 3.0397E-02 | -4.4557E-07 | -8.1291E-09 | -1.1544E-10 | 7.086E-14 | 8.9393E-17 |
| 11 | 0 | 0 | -1.1635E-04 | 1.3621E-08 | -2.3693E-12 | -7.5056E-16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20 | mm | 0.08 | printed | data of embodiment 5 |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | data of embodiment 5 |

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
