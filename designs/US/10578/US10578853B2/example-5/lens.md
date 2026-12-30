# Objective for a capsule endoscope, 2 elements, 0.993 mm, f/3.224

- lens: US10578853B2/example-5
- source: US10578853B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.993
- f_number: 3.224
- half_field_deg: 81
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for a capsule endoscope from the patent "Image forming optical system, image pickup
apparatus, optical apparatus, and capsule endoscope" by OLYMPUS CORPORATION. It has 2 lens elements.
It is tiny, sees 162 degrees and forms its image on a sphere that is concave to the object. A good
test of rays with very large angles and of a curved image surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10.1 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 81 degrees.
- Image: surface 6, sphere with the radius -1.506.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.422 | 0.49 | 1.53110/56.00 | asphere |
| 2 | -1.934 | 0.05 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | infinity | 0.42 | 1.53110/56.00 |  |
| 5 | -0.69 | 0.97 | air |  |
| 6 | -1.506 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -6.27531E-01 | 1.03387E+00 | -5.8899E-01 |
| 2 | 0 | 5.30326E-01 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.993 | mm | 0.00397 | printed | data of Example 5 in text.md |
| ih | image height of the chief ray, magnitude | 81 deg | 0.975 | mm | 0.0195 | printed | data of Example 5 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Surface 1: the table prints the radius -8.422. The printed focal length of the first lens, 2.998,
  and the condition R2e/R11 = -0.082 need +8.422, and with it focal length, image distance and image
  height of the whole lens fit too. +8.422 is used.
- Focal lengths: the printed ones are about 0.4 % shorter than the table gives. This is what the
  index at the e line instead of the d line would do.
- Field: the patent prints the full angle with a minus sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
