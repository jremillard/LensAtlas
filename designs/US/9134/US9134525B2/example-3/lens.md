# Viewfinder eyepiece, 3 elements, 22.24 mm

- lens: US9134525B2/example-3
- source: US9134525B2
- example: Example 3, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 22.24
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
| 1 | 12.8083 | 4.32 | 1.53110 / 55.91 | element 1, asphere |
| 2 | -14.802 | 0.6 | air |  |
| 3 | 261.1676 | 1.84 | 1.63980 / 23.26 | element 2 |
| 4 | 15.4973 | 13.95 | air | asphere |
| 5 | 80.8097 | 2.2 | 1.53110 / 55.91 | element 3 |
| 6 | infinity | 1.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.296 | -4.5294E-05 | -2.1781E-06 | 5.8682E-09 |
| 4 | -1.50322 | 2.4856E-04 | 1.977E-08 | -5.5301E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.24 | mm | 0.089 | printed | table 3 |
| im | paraxial image distance from the last surface |  | 1.19 | mm | 0.03 | printed | table 3 |
| f_L1 | focal length of surfaces 5 to 6 alone |  | 152.1553 | mm | 0.609 | printed | table 3 |
| f_L2 | focal length of surfaces 3 to 4 alone |  | -25.8256 | mm | 0.103 | printed | table 3 |
| f_L3 | focal length of surfaces 1 to 2 alone |  | 13.6709 | mm | 0.0547 | printed | table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints kappa, which is 1 for a sphere. The table has K = kappa - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
