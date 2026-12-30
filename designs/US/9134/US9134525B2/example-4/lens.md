# Viewfinder eyepiece, 4 elements, 23.76 mm

- lens: US9134525B2/example-4
- source: US9134525B2
- example: Example 4, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 23.76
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
| 1 | 150.66 | 2.64 | 1.53110 / 55.91 | element 1 |
| 2 | -16.1118 | 0.6 | air |  |
| 3 | 10.512 | 3.49 | 1.53110 / 55.91 | element 2, asphere |
| 4 | -36.109 | 0.6 | air |  |
| 5 | -113.4125 | 1.1 | 1.58276 / 30.33 | element 3 |
| 6 | 7.3996 | 14.37 | air | asphere |
| 7 | 69.2988 | 1.27 | 1.60311 / 60.66 | element 4 |
| 8 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0.36687 | -2.7848E-04 | 7.9828E-07 | -5.4046E-08 |
| 6 | -1.12321 | -5.4536E-05 | 3.9673E-06 | -1.481E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.76 | mm | 0.095 | printed | table 4 |
| im | paraxial image distance from the last surface |  | 0 | mm | 0.03 | printed | table 4 |
| f_L1 | focal length of surfaces 7 to 8 alone |  | 114.902 | mm | 0.46 | printed | table 4 |
| f_L2 | focal length of surfaces 5 to 6 alone |  | -11.8799 | mm | 0.0475 | printed | table 4 |
| f_L3 | focal length of surfaces 3 to 4 alone |  | 15.7392 | mm | 0.063 | printed | table 4 |
| f_L4 | focal length of surfaces 1 to 2 alone |  | 27.5572 | mm | 0.11 | printed | table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints kappa, which is 1 for a sphere. The table has K = kappa - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
