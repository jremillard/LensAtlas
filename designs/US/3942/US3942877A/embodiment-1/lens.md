# Optical disc lens, 4 elements, 7.3762 mm

- lens: US3942877A/embodiment-1
- source: US3942877A
- example: Table in text.md
- type: optical disc lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.3762
- half_field_deg: 2.58
- wavelength_um: 0.6328
- reading: AI

## Description

An optical disc lens by Bell & Howell Company from the patent "Short focal length Petzval-type
optical system". It has 4 elements with spherical surfaces only. The focal length is 7.3762 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 632.8 nm, calculated from the printed glass (index 1.785 and Abbe number
  25.8 at the d line).
- The patent gives all lengths in inches. They are multiplied by 25.4 here.

## System

- Object at a distance of 139.7 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.45. This is on the side of the image.
- Half field: 2.58 degrees.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.35302 | 2.2606 | 1.7786 / 25.8 | element 1 |
| 2 | -43.30446 | 0.41402 | air |  |
| 3 | -11.56208 | 1.016 | 1.7786 / 25.8 | element 2 |
| 4 | -22.7838 | 8.58774 | air |  |
| 5 | 13.50772 | 2.16408 | 1.7786 / 25.8 | element 3 |
| 6 | -36.25342 | 0.127 | air |  |
| 7 | 4.73456 | 2.18694 | 1.7786 / 25.8 | element 4 |
| 8 | 6.57606 | 3.353449 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.3762 | mm | 0.03 | printed | Table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length is 0.2904 inch.
- The printed back focal length is 0.1320 inch (3.353 mm). It does not belong to light from
  infinity, for which the focus is at 0.117 inch. An object about 5.5 inches in front of the lens
  gives it, and then the image is sharp. The object distance was calculated from the printed image
  distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
