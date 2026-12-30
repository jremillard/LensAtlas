# Objective for a capsule endoscope, 3 elements, 0.857 mm, f/2.913

- lens: US10578853B2/example-11
- source: US10578853B2
- example: Example 11, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.857
- f_number: 2.913
- half_field_deg: 81.5
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for a capsule endoscope from the patent "Image forming optical system, image pickup
apparatus, optical apparatus, and capsule endoscope" by OLYMPUS CORPORATION. It has 3 lens elements.
It is tiny, sees 163 degrees and forms its image on a sphere that is concave to the object. A good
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
- Half field: 81.5 degrees.
- Image: surface 7, sphere with the radius -9.785.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10 | 0.3 | 1.53110/56.00 | asphere |
| 2 | 4.442 | 0.02 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 8.146 | 0.3 | 1.84666/23.78 |  |
| 5 | 0.806 | 0.35 | 1.80610/40.92 |  |
| 6 | -0.658 | 0.97 | air |  |
| 7 | -9.785 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -5.46945E-01 | 3.59115E+00 | -7.35098E+00 |
| 2 | 0 | 3.11619E+00 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.857 | mm | 0.00343 | printed | data of Example 11 in text.md |
| ih | image height of the chief ray, magnitude | 81.5 deg | 0.975 | mm | 0.0195 | printed | data of Example 11 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Focal lengths: the printed ones are about 0.4 % shorter than the table gives. This is what the
  index at the e line instead of the d line would do.
- Field: the patent prints the full angle with a minus sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
