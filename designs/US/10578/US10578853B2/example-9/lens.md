# Objective for a capsule endoscope, 2 elements, 0.986 mm, f/3.325

- lens: US10578853B2/example-9
- source: US10578853B2
- example: Example 9, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.986
- f_number: 3.325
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
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 81 degrees.
- Image: surface 6, sphere with the radius -1.503.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | -19.712 | 0.46 | 1.53110/56.00 | asphere |
| 3 | -0.657 | 0.05 | air | asphere |
| 4 | infinity | 0.3 | 1.53110/56.00 |  |
| 5 | -1.951 | 0.9 | air |  |
| 6 | -1.503 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.69752E+00 | 8.48174E+01 | -4.79152E+03 | 8.61262E+04 |
| 3 | 0 | 1.57455E-01 | -5.33428E+00 | 2.21803E+01 | -8.34925E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.986 | mm | 0.00394 | printed | data of Example 9 in text.md |
| ih | image height of the chief ray, magnitude | 81 deg | 0.975 | mm | 0.0195 | printed | data of Example 9 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Focal lengths: the printed ones are about 0.4 % shorter than the table gives. This is what the
  index at the e line instead of the d line would do.
- Field: the patent prints the full angle with a minus sign.
- Focal length: the table gives 0.9905 mm, the patent prints 0.986.
- The table was read by an AI from the text of the patent and traced before it was taken.
