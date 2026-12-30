# Reproduction lens, 5 elements, 30.59 mm, f/5

- lens: US6507444B2/example-a
- source: US6507444B2
- example: Numerical Example A in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 30.59
- f_number: 5
- half_field_deg: 30
- magnification: -0.18898
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Imaging lens and image reading
apparatus using it". It has 5 elements with spherical surfaces only. The focal length is 30.59 mm at
f/5, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 198.062 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.355 | 1.78 | 1.772 / 49.6 | element 1 |
| 2 | 38.957 | 0.64 | air |  |
| 3 | -52.772 | 1.98 | 1.64 / 34.5 | element 2 |
| 4 | 14.188 | 1.99 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 20 | 4.97 | 1.772 / 49.6 | element 3 |
| 7 | -18.385 | 0.32 | air |  |
| 8 | -13.512 | 5.8 | 1.847 / 23.8 | element 4 |
| 9 | -17.011 | 9.33 | air |  |
| 10 | -10.367 | 1.57 | 1.699 / 30.1 | element 5 |
| 11 | -23.401 | 16.37045 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.59 | mm | 0.16 | printed | Example A in text.md |
| m | magnification |  | -0.18898 |  | 0.0009449 | printed | Example A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the focal length for the e line (fe) and the index with three decimals, most
  likely at the d line. So the calculated focal length differs by 0.4 to 0.5 %.
- Object distance: calculated from the printed magnification, -0.18898, like the distance of the
  image.
- Example A is the lens of the prior art that the patent compares its examples with.
- The table was read by an AI from the text of the patent and traced before it was taken.
