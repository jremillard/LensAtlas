# Viewfinder eyepiece, 3 elements, 24.79 mm

- lens: US9134525B2/example-2
- source: US9134525B2
- example: Example 2, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 24.79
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
| 1 | 11.9469 | 4.97 | 1.54410 / 55.91 | element 1, asphere |
| 2 | -7.1199 | 1.66 | air | asphere |
| 3 | -29.9013 | 1.61 | 1.58276 / 30.33 | element 2 |
| 4 | 5.709 | 12.97 | air | asphere |
| 5 | 53.4081 | 1.37 | 1.71736 / 29.51 | element 3 |
| 6 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -13.5206 | 6.2189E-04 | -1.0942E-05 | 6.6859E-08 |
| 2 | -3.20658 | 3.4935E-04 | -9.8856E-06 | 8.1919E-08 |
| 4 | -0.72983 | -1.8938E-03 | 6.1539E-05 | -1.0328E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.79 | mm | 0.0992 | printed | table 2 |
| im | paraxial image distance from the last surface |  | 0 | mm | 0.03 | printed | table 2 |
| f_L1 | focal length of surfaces 5 to 6 alone |  | 74.4508 | mm | 0.298 | printed | table 2 |
| f_L2 | focal length of surfaces 3 to 4 alone |  | -8.0912 | mm | 0.0324 | printed | table 2 |
| f_L3 | focal length of surfaces 1 to 2 alone |  | 9.0291 | mm | 0.0361 | printed | table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A4 of surface 6 of the patent (here surface 1) is printed as 6.2189E-04. It is read as
  -6.2189E-04. As printed, light on the axis is blurred over 0.8 mm; with the other sign all fields
  come together within 0.03 mm.
- The patent prints kappa, which is 1 for a sphere. The table has K = kappa - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
