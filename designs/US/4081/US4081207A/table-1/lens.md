# Infrared Petzval lens with rotating prisms, 3 inch, f/1.2

- lens: US4081207A/table-1
- source: US4081207A
- example: Table I, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 76.2
- f_number: 1.2
- half_field_deg: 2.4
- wavelength_um: 3.5
- reading: AI

## Description

A Petzval lens for the infrared from 1 to 5 um. Between its two groups stands a pair of prisms that
turns around the axis: the picture of a long thin detector sweeps around in a circle and scans the
whole field.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 3.5 um.

## System

- Object at infinity.
- Stop: surface 1, diameter 63.5.
- Entrance pupil diameter 63.5.
- Half field: 2.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127 | 8.89 | 2.436 |  |
| 2 | 314.6806 | 3.81 | air |  |
| 3 | -285.75 | 3.81 | 2.436 |  |
| 4 | -462.788 | 2.54 | air |  |
| 5 | infinity | 47.498 | 1.412 | prism of the derotator |
| 6 | infinity | 14.224 | air |  |
| 7 | infinity | 53.848 | 1.412 | prism of the derotator |
| 8 | infinity | 2.54 | air |  |
| 9 | 45.4025 | 5.08 | 2.436 |  |
| 10 | 96.52 | 2.54 | air |  |
| 11 | 3175 | 2.54 | 2.436 |  |
| 12 | 1541.4625 | 27.97081 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 76.2 | mm | 1 | printed | text, paragraph 3: 3 inches, a rounded number |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives lengths in inches. They were multiplied by 25.4 here.
- The two prisms are unfolded: each is a plane plate with the length of the light path in the glass.
- The focal length is 2.96 inches, calculated; the patent rounds to 3. The text asks for 1 inch or
  more behind the last lens, the table gives 1.10 inches.
- The text calls the first lens element convex on both sides and the second concave on both sides.
  The signs of the table are taken: with other signs the focal length does not fit (2.40 or 2.81
  inches).
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Doubtful value** `f` (calculated 75.1737): the reason is given in the notes above.
