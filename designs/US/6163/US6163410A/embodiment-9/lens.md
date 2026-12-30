# Lens with a gradient index element for an electronic camera, 3 elements, 7.52 mm, f/2.9

- lens: US6163410A/embodiment-9
- source: US6163410A
- example: Embodiment 9, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere
- materials: model glass, gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 7.52
- f_number: 2.9
- half_field_deg: 29.5
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Olympus for an electronic still camera. One of its elements has an index that falls from
the axis to the rim (gradient index), which gives a thick plate or meniscus the power of a lens. 3
elements, all surfaces spherical. The plates at the end are filters and the cover glass of the
sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Gradient index: n(r) = N0 + N1 r² in the material, where r is the distance from the axis in mm.
  The index does not change along z.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | air | stop |
| 2 | -4.2544 | 3.3444 | gradient | element 1 |
| 3 | -8.1332 | 3.0948 | air |  |
| 4 | 10.1395 | 3.96 | 1.80610 / 40.92 | element 2 |
| 5 | -4.6038 | 0.7983 | 1.84666 / 23.78 | element 3 |
| 6 | -25.3258 | 2.4766 | air |  |
| 7 | infinity | 1.6 | 1.51633 / 64.14 | filter or cover plate |
| 8 | infinity | 1.6 | 1.51633 / 64.14 | filter or cover plate |
| 9 | infinity | 0.5 | air |  |
| 10 | infinity | 0.75 | 1.48749 / 70.23 | filter or cover plate |
| 11 | infinity | 1.1912 | air | to the image |

Materials are index / Abbe number, or `gradient` for the element in the next table.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.5876 | 1.65 | -9.2600E-03 |
| 1 | 0.6563 | 1.64487 | -9.2558E-03 |
| 1 | 0.4861 | 1.66197 | -9.2699E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.52 | mm | 0.0301 | printed | lens table of Embodiment 9 in text.md |
| bf | back focal distance |  | 1.1912 | mm | 0.004 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced with the gradient (the rod cut into 24 slices): focal length 7.521 mm, image 1.1913 mm
  behind the last surface. The table prints 1.1912 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
