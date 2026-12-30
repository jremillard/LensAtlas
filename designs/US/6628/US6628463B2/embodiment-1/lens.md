# Two-lens camera lens for a single-use camera, f = 33 mm, f/6.43, embodiment 1

- lens: US6628463B2/embodiment-1
- source: US6628463B2
- example: Embodiment 1, Tables 1 and 2, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.15
- f_number: 6.43
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: AI

## Description

A cheap wide-angle lens by Fuji for a film camera that is used once. Two plastic lenses, one
aspheric face on each. The film is bent along its length to follow the curved picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34 degrees.
- Image plane: curved film. Its radius is -149.33 mm toward the corner of the picture; the film is
  bent to a radius of 100 mm along its length only.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.29 | 1.6 | 1.492 / 57.5 |  |
| 2 | 4.106 | 0.82 | air | asphere |
| 3 | infinity | 0.17 | air | flare stop |
| 4 | infinity | 0.41 | air | smaller stop |
| 5 | infinity | 0.79 | 1.492 / 57.5 |  |
| 6 | -20.294 | 0.15 | air | asphere |
| 7 | infinity | 28.334 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.558419 | -1.11893E-05 | 0 | 0 |
| 6 | 0 | -5.95526E-04 | 1.64995E-05 | -9.61223E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.15 | mm | 0.3 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last distance is the one behind the stop. The table also lists -0.25 mm for the image surface,
  the shift from there to the best focus.
- A second shutter setting works at f/10, through the smaller stop.
- The stop with the row "Stop aperture" stands behind the second lens. The flare stop and the
  smaller stop between the lenses are listed as flat rows.
- As printed, the focal length comes out 0.8 % and that of the first lens 2.7 % too short. One of
  the two radii of the first lens must be off by 0.01 mm: 4.299 for surface 1 or 4.096 for surface 2
  would both fit. The printed numbers are kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
