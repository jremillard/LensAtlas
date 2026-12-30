# Objective for a capsule endoscope, 4 elements, 0.853 mm, f/2.935

- lens: US10578853B2/example-14
- source: US10578853B2
- example: Example 14, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.853
- f_number: 2.935
- half_field_deg: 82
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for a capsule endoscope from the patent "Image forming optical system, image pickup
apparatus, optical apparatus, and capsule endoscope" by OLYMPUS CORPORATION. It has 4 lens elements.
It is tiny, sees 164 degrees and forms its image on a sphere that is concave to the object. A good
test of rays with very large angles and of a curved image surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10.1 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 82 degrees.
- Image: surface 9, sphere with the radius -9.571.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20 | 0.3 | 1.58913/61.15 | asphere |
| 2 | 0.718 | 0.05 | air |  |
| 3 | 0.6 | 0.3 | 1.80610/40.88 |  |
| 4 | 1.791 | 0.02 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 7.537 | 0.3 | 1.84666/23.78 |  |
| 7 | 0.806 | 0.4 | 1.80610/40.92 |  |
| 8 | -0.718 | 0.82 | air |  |
| 9 | -9.571 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -2.27121E-01 | 6.39527E-01 | -5.4481E-01 |
| 4 | 0 | 1.75994E+00 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.853 | mm | 0.00341 | printed | data of Example 14 in text.md |
| ih | image height of the chief ray, magnitude | 82 deg | 0.975 | mm | 0.0195 | printed | data of Example 14 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Focal lengths: the printed ones are about 0.4 % shorter than the table gives. This is what the
  index at the e line instead of the d line would do.
- Field: the patent prints the full angle with a minus sign.
- Focal length: the table gives 0.8566 mm, the patent prints 0.853.
- The table was read by an AI from the text of the patent and traced before it was taken.
