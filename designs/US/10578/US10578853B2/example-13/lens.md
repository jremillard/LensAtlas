# Objective for a capsule endoscope, 2 elements, 0.98 mm, f/3.424

- lens: US10578853B2/example-13
- source: US10578853B2
- example: Example 13, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.98
- f_number: 3.424
- half_field_deg: 80.5
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for a capsule endoscope from the patent "Image forming optical system, image pickup
apparatus, optical apparatus, and capsule endoscope" by OLYMPUS CORPORATION. It has 2 lens elements.
It is tiny, sees 161 degrees and forms its image on a sphere that is concave to the object. A good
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
- Half field: 80.5 degrees.
- Image: surface 6, sphere with the radius -1.944.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.53110/56.00 |  |
| 2 | 1.32 | 0.08 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | infinity | 0.3 | 1.53110/56.00 |  |
| 5 | -0.417 | 1.19 | air | asphere |
| 6 | -1.944 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 7.73568E+00 | -1.60978E+02 | 2.8909E+03 |
| 5 | 0 | -8.07828E-01 | -5.98277E+00 | 6.06276E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.98 | mm | 0.00392 | printed | data of Example 13 in text.md |
| ih | image height of the chief ray, magnitude | 80.5 deg | 0.975 | mm | 0.0195 | printed | data of Example 13 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Focal lengths: the printed ones are about 0.4 % shorter than the table gives. This is what the
  index at the e line instead of the d line would do.
- Field: the patent prints the full angle with a minus sign.
- Focal length: the table gives 0.9875 mm, the patent prints 0.98.
- The table was read by an AI from the text of the patent and traced before it was taken.
