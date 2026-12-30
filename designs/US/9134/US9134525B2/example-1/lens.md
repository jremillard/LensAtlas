# Viewfinder eyepiece, 3 elements, 23.6 mm

- lens: US9134525B2/example-1
- source: US9134525B2
- example: Example 1, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 23.6
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by Nikon to look at a small display in a camera. The display touches the first lens or
lies close to it. The eye sees the picture 1 m away (-1 diopter).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The surfaces are in the order from the eye to the display, so the order of the patent is turned
  round. The stop is the pupil of the eye.
- The object distance is negative: the light from the eye is already converging, toward the place of
  the picture 1 m from the eye.

## System

- Object at a distance of -983 from surface 1.
- Stop: 17 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.5966 | 4.06 | 1.53110 / 55.91 | element 1, asphere |
| 2 | -25.3244 | 1.22 | air |  |
| 3 | 28.7686 | 2.46 | 1.63980 / 23.26 | element 2 |
| 4 | 8.3313 | 13.64 | air | asphere |
| 5 | 91.1429 | 1.21 | 1.59270 / 35.31 | element 3 |
| 6 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.13318 | -2.111E-04 | 7.1482E-07 | -3.7871E-08 |
| 4 | -1.78767 | 4.1624E-04 | 7.6701E-06 | -4.9487E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.6 | mm | 0.0944 | printed | table 5, f1/fe = 6.516 |
| im | paraxial image distance from the last surface |  | 0 | mm | 0.03 | printed | table 1 |
| f_L1 | focal length of surfaces 5 to 6 alone |  | 153.7755 | mm | 0.615 | printed | table 1 |
| f_L2 | focal length of surfaces 3 to 4 alone |  | -19.2339 | mm | 0.0769 | printed | table 1 |
| f_L3 | focal length of surfaces 1 to 2 alone |  | 13.6538 | mm | 0.0546 | printed | table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 1 prints fe = 22.59, which is the length TL of the eyepiece once more. The focal length
  23.60 follows from f1/fe = 6.516 in table 5 and from the lens table.
- The patent prints kappa, which is 1 for a sphere. The table has K = kappa - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
