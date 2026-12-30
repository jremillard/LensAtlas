# Camera lens, 6 elements, 296.5 mm, f/5.6

- lens: US5073017A/numerical-embodiment
- source: US5073017A
- example: Numerical Embodiment in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 296.5
- f_number: 5.6
- half_field_deg: 2.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Image deflecting device". It has 6 elements
with spherical surfaces only. The focal length is 296.5 mm at f/5.6, with a half field of 2.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.5 | 8.5 | 1.56384 / 60.7 | element 1 |
| 2 | -121.75 | 3.15 | air |  |
| 3 | -111.8 | 4.6 | 1.6727 / 32.1 | element 2 |
| 4 | -1945.2 | 52.93 | air |  |
| 5 | 28.17 | 4.47 | 1.58913 / 61 | element 3 |
| 6 | 25.6 | 6.35 | air |  |
| 7 | infinity | 1.3 | air | stop |
| 8 | 291.68 | 2.6 | 1.76182 / 26.6 | element 4 |
| 9 | 848.95 | 1.6 | 1.4059 / 52 | element 5 |
| 10 | 96.36 | 70 | air |  |
| 11 | infinity | 1.5 | 1.51633 / 64.1 | element 6 |
| 12 | infinity | 97.32255 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 296.5 | mm | 1.19 | printed | Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 293.78). The
  printed focal length is rounded.
- The text prints FNO = 1:56; the calculation in the text uses F-value 5.6.
- Surface 10 closes an elastic body of silicone rubber (index 1.4059) that is tilted to steady the
  image.
- The table was read by an AI from the text of the patent and traced before it was taken.
