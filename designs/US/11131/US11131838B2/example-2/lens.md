# Solid lens with a mirror, 27.0 mm, example 2

- lens: US11131838B2/example-2
- source: US11131838B2
- example: Table 3 in text.md
- type: camera lens with mirror
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.0
- f_number: 2.0
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: AI

## Description

Lens and mirror in one block of four glass elements, for a camera or a projector with a wide field.
By Canon Kabushiki Kaisha, from the patent "Optical system, and imaging apparatus and projecting
apparatus having the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34 degrees.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 24.3155 | 12 | 1.92119 / 24 | element 1 |
| 2 | sphere | 11.8959 | 9.346 | 1.6779 / 55.3 | element 2 |
| 3 | sphere | 15.8236 | 12 | 1.60863 / 46.6 | element 3, cemented, stop |
| 4 | sphere | 90.0982 | 6.562 | 1.62041 / 60.3 | element 4 |
| 5 | even asphere | -77.9645 | -6.562 | mirror | mirror on the back of element 4 |
| 6 | sphere | 90.0982 | -10 | 1.60863 / 46.6 | element 3 again |
| 7 | sphere | 100.1456 | -1 | air |  |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.227421 | 1.17917E-06 | 1.4894E-09 | 5.63951E-13 | 1.66412E-15 | 0 |
| 5 | -1.35136 | 4.99534E-07 | -1.59303E-09 | -7.3239E-12 | 5.10788E-14 | -1.19504E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (size, without its sign) | rays near the axis | 27 | mm | 0.06 | printed | Table 3 in text.md |
| image | distance of the image from the last surface | object at infinity | -1 | mm | 0.02 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens faces share nearly one center of curvature (monocentric lens with a mirror).
- Fields: 15 degrees to both sides across, and 14 to 34 degrees on one side of the axis upwards. The
  other side is free for the picture.
- The light goes back through the block after the mirror and leaves it beside the entrance; the
  picture lies on one side of the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
