# Objective for a capsule endoscope, 2 elements, 0.856 mm, f/2.953

- lens: US10578853B2/example-10
- source: US10578853B2
- example: Example 10, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.856
- f_number: 2.953
- half_field_deg: 81.5
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for a capsule endoscope from the patent "Image forming optical system, image pickup
apparatus, optical apparatus, and capsule endoscope" by OLYMPUS CORPORATION. It has 2 lens elements.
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
- Image: surface 6, asphere with the radius -9.807 and the terms in the table.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.802 | 0.3 | 1.53110/56.00 | asphere |
| 2 | 7.707 | 0.05 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | infinity | 0.33 | 1.53110/56.00 |  |
| 5 | -0.427 | 0.98 | air |  |
| 6 | -9.807 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.55684E-01 | 2.55471E+00 | -5.39397E+00 | 0 |
| 2 | 0 | 4.91252E+00 | 0 | 0 | 0 |
| 6 | 0 | -1.095300E+00 | 1.893100E+00 | -6.955500E-01 | -2.085800E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.856 | mm | 0.00342 | printed | data of Example 10 in text.md |
| ih | image height of the chief ray, magnitude | 81.5 deg | 0.975 | mm | 0.0195 | printed | data of Example 10 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Focal lengths: the printed ones are about 0.4 % shorter than the table gives. This is what the
  index at the e line instead of the d line would do.
- Field: the patent prints the full angle with a minus sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
