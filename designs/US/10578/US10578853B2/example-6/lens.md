# Objective for a capsule endoscope, 2 elements, 0.974 mm, f/3.282

- lens: US10578853B2/example-6
- source: US10578853B2
- example: Example 6, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.974
- f_number: 3.282
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for a capsule endoscope from the patent "Image forming optical system, image pickup
apparatus, optical apparatus, and capsule endoscope" by OLYMPUS CORPORATION. It has 2 lens elements.
It is tiny, sees 160 degrees and forms its image on a sphere that is concave to the object. A good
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
- Half field: 80 degrees.
- Image: surface 6, sphere with the radius -2.41.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | -1.471 | 0.3 | 1.63493/23.89 | asphere |
| 3 | -1.685 | 0.05 | air | asphere |
| 4 | 30.637 | 0.3 | 1.77250/49.60 |  |
| 5 | -0.819 | 1.15 | air |  |
| 6 | -2.41 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.5294E+00 | 4.61522E+01 | -2.70647E+03 | 5.2816E+04 |
| 3 | 0 | 2.92858E-01 | -1.48191E+01 | 1.78831E+02 | -5.81275E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.974 | mm | 0.0039 | printed | data of Example 6 in text.md |
| ih | image height of the chief ray, magnitude | 80 deg | 0.975 | mm | 0.0195 | printed | data of Example 6 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Focal lengths: the printed ones are about 0.4 % shorter than the table gives. This is what the
  index at the e line instead of the d line would do.
- Field: the patent prints the full angle with a minus sign.
- Focal length: the table gives 0.9794 mm, the patent prints 0.974.
- The table was read by an AI from the text of the patent and traced before it was taken.
