# Wide-field eyepiece, focal length 26.5 mm, 51 degrees, 5 elements

- lens: US4054370A/table-2
- source: US4054370A
- example: TABLE 2
- type: eyepiece
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 25.61
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece of five elements for looking at the picture of a small image tube or of an objective
lens. The table runs from the eye to the picture. The place of the eye is the stop. By Bell &
Howell.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 29.9974 in front of surface 1, as printed in the patent.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 25.61 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.33314 | 7.366 | 1.691 / 54.8 | L1 |
| 2 | -54.33314 | 0.1778 | air |  |
| 3 | 19.63928 | 10.19302 | 1.691 / 54.8 | L2 |
| 4 | 280.15184 | 1.778 | 1.805 / 25.4 | L3, cemented |
| 5 | 14.11732 | 2.9464 | air |  |
| 6 | 23.00732 | 5.59308 | 1.788 / 50.5 | L4 |
| 7 | -153.34996 | 2.29362 | air |  |
| 8 | -24.79802 | 1.524 | 1.805 / 25.4 | L5 |
| 9 | infinity | 4.80568 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.4998 | mm | 0.106 | printed | TABLE 2 |
| bf | back focus |  | 4.8057 | mm | 0.1 | printed | TABLE 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent is in inches. All lengths are multiplied by 25.4.
- In the patent a plus sign means a convex face of the element and a minus sign a concave face. The
  table here uses the usual signs, so R2, R4, R6 and R8 have the opposite sign. The two faces of the
  first element curve in opposite directions, although the text calls it a meniscus. Only this
  reading gives the printed focal length and back focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
