# Objective for a capsule endoscope, 2 elements, 0.991 mm, f/3.34

- lens: US10578853B2/example-7
- source: US10578853B2
- example: Example 7, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.991
- f_number: 3.34
- half_field_deg: 86.5
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for a capsule endoscope from the patent "Image forming optical system, image pickup
apparatus, optical apparatus, and capsule endoscope" by OLYMPUS CORPORATION. It has 2 lens elements.
It is tiny, sees 173 degrees and forms its image on a sphere that is concave to the object. A good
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
- Half field: 86.5 degrees.
- Image: surface 6, sphere with the radius -1.491.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | -3.775 | 0.3 | 1.63493/23.89 | asphere |
| 3 | -4.623 | 0.05 | air | asphere |
| 4 | -37.325 | 0.3 | 1.77250/49.60 |  |
| 5 | -0.764 | 1.13 | air |  |
| 6 | -1.491 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.00244E+00 | 3.67646E+01 | -2.55931E+03 | 4.05208E+04 |
| 3 | 0 | 3.76741E-01 | -1.46146E+01 | 1.55644E+02 | -4.99373E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.991 | mm | 0.00396 | printed | data of Example 7 in text.md |
| ih | image height of the chief ray, magnitude | 86.5 deg | 0.975 | mm | 0.0195 | printed | data of Example 7 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Focal lengths: the printed ones are about 0.4 % shorter than the table gives. This is what the
  index at the e line instead of the d line would do.
- Field: the patent prints the full angle with a minus sign.
- Focal length: the table gives 0.9961 mm, the patent prints 0.991.
- The table was read by an AI from the text of the patent and traced before it was taken.
