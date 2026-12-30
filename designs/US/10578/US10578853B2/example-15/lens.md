# Objective for a capsule endoscope, 2 elements, 0.966 mm, f/3.316

- lens: US10578853B2/example-15
- source: US10578853B2
- example: Example 15, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.966
- f_number: 3.316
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
- Image: surface 6, sphere with the radius -2.149.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.808 | 0.3 | 1.58313/59.38 | asphere |
| 2 | infinity | 0 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | infinity | 0.53 | 1.80610/40.88 |  |
| 5 | -0.749 | 1.11 | air | asphere |
| 6 | -2.149 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.59032E+00 | 1.72225E+01 | -7.34033E+01 |
| 5 | 0 | -2.02944E-02 | -5.15218E-01 | -2.59305E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.966 | mm | 0.00386 | printed | data of Example 15 in text.md |
| ih | image height of the chief ray, magnitude | 80.5 deg | 0.975 | mm | 0.0195 | printed | data of Example 15 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Focal lengths: the printed ones are about 0.4 % shorter than the table gives. This is what the
  index at the e line instead of the d line would do.
- Field: the patent prints the full angle with a minus sign.
- Focal length: the table gives 0.9727 mm, the patent prints 0.966.
- The table was read by an AI from the text of the patent and traced before it was taken.
