# Objective for a capsule endoscope, 4 elements, 0.853 mm, f/3.182

- lens: US10578853B2/example-12
- source: US10578853B2
- example: Example 12, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.853
- f_number: 3.182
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
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 82 degrees.
- Image: surface 8, sphere with the radius -9.636.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20 | 0.3 | 1.58913/61.15 | asphere |
| 2 | 0.8 | 0.3 | 1.80610/40.88 |  |
| 3 | 4.197 | 0.01 | air | asphere |
| 4 | infinity | 0 | air | stop |
| 5 | 22.625 | 0.3 | 1.84666/23.78 |  |
| 6 | 0.806 | 0.4 | 1.80610/40.92 |  |
| 7 | -0.675 | 0.88 | air |  |
| 8 | -9.636 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -2.81491E-01 | 8.35553E-01 | -7.60061E-01 |
| 3 | 0 | 1.86377E+00 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.853 | mm | 0.00341 | printed | data of Example 12 in text.md |
| ih | image height of the chief ray, magnitude | 82 deg | 0.975 | mm | 0.0195 | printed | data of Example 12 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Focal lengths: the printed ones are about 0.4 % shorter than the table gives. This is what the
  index at the e line instead of the d line would do.
- Field: the patent prints the full angle with a minus sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
