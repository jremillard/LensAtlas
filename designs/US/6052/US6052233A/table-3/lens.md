# Camera lens, 1 element, 24 mm, f/10

- lens: US6052233A/table-3
- source: US6052233A
- example: Table III in text.md
- type: camera lens
- elements: 1
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.0
- f_number: 10
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

A single plastic lens by Fuji from the patent "Taking lens and camera equipped with the same", for a
simple camera with a fixed focus. The meniscus stands in front of the stop, and the film is bent,
which helps against the curved picture of a single lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.83 | 1.17 | 1.492 / 57.5 | element 1 |
| 2 | 7.5 | 2.12 | air |  |
| 3 | infinity | 0.6 | air | stop |
| 4 | infinity | 19.44974 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.15 | printed | Table III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens gives 24.09 mm. The index is printed with three decimals and the radii are rounded, so
  the tolerance is a little wider.
- The film is bent along its length with a radius of 80 mm, its hollow side toward the lens. Here
  the image is a plane. The film is 16.7 x 30.2 mm.
- Surfaces 3 and 4 are the front and back of the aperture plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
