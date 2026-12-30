# Lens that prints the date on film in a camera, 5.44 mm, 1 to 1

- lens: US6507710B1/example-6
- source: US6507710B1
- example: Example 6 in text.md
- type: projection lens
- elements: 1
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.44
- wavelength_um: 0.5876
- reading: AI

## Description

A single plastic lens by Fuji Photo Film for a one-time-use camera. It projects a tiny display with
the date onto the film, about 1 to 1. Both faces are spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index and the Abbe number are those of the d line.

## System

- Object at a distance of 9.85 from surface 1.
- Stop: 0.78 in front of surface 1.
- Aperture: 1.19 mm diameter at the stop.
- Field: not given in the text.
- Image plane: at the paraxial focus of the table, compared below with the printed distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.62 | 0.97 | 1.492 / 57.5 | plastic |
| 2 | -2.262 | 11.26645 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.44 | mm | 0.0218 | printed | text before the table in text.md |
| bf | paraxial image distance |  | 11.28 | mm | 0.0451 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 0, the object, is a small liquid crystal display (long side 3.0 mm, its center 2.00 mm
  beside the axis). The image is about the same size.
- The best focus is printed 1.09 mm in front of the paraxial one, because the lens has no aspheric
  face.
- The table was read by an AI from the text of the patent and traced before it was taken.
