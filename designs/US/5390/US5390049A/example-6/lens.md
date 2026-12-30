# Camera lens, 1 elements, 30 mm, f/9.7

- lens: US5390049A/example-6
- source: US5390049A
- example: Example 6 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30
- f_number: 9.7
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: AI

## Description

The lens of a single-use camera by Konica, from the patent "Photographic lens". It is one thin
meniscus with the stop behind it. The film is bent to match the curved picture that such a simple
lens makes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.949 | 1.25 | 1.492 / 57 | element 1 |
| 2 | 9.254 | 3.71 | air |  |
| 3 | infinity | 24.3061 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30 | mm | 0.12 | printed | Example 6 in text.md |
| bf | paraxial focus from the last surface | total length minus the printed thicknesses | 24.34 | mm | 0.11 | printed | example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed total length of 29.3 mm reaches from the first face to the image.
- The film is bent to a cylinder with its hollow side towards the lens. Example 10 of the text gives
  a radius of 110 mm; other radii from 80 to 300 mm are allowed.
- The table was read by an AI from the text of the patent and traced before it was taken.
