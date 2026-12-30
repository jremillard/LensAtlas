# Endoscope objective, 4 elements, 0.699 mm, f/5.312

- lens: US11016283B2/example-4
- source: US11016283B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.699
- f_number: 5.312
- half_field_deg: 59.75
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system, image pickup apparatus, and
endoscope" by OLYMPUS CORPORATION. It has 4 lens elements, one pair of them cemented, and sees 119.5
degrees at f/5.312. The printed field angle and image height follow from a real chief ray, which
makes it a good test of strong distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 13.9 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.88300/40.76 |  |
| 2 | 0.82 | 0.17 | air |  |
| 3 | infinity | 0.44 | 1.52100/65.13 | plane-parallel plate |
| 4 | infinity | 0.02 | air |  |
| 5 | infinity | 0.03 | air | stop |
| 6 | -4.433 | 0.78 | 1.81600/46.62 |  |
| 7 | -0.75 | 0.08 | air |  |
| 8 | 2.172 | 0.68 | 1.64000/60.08 |  |
| 9 | -0.823 | 0.2 | 1.95906/17.47 |  |
| 10 | -3.048 | 0.3 | air |  |
| 11 | infinity | 0.98 | 1.51633/64.14 | plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.699 | mm | 0.0028 | printed | data of Example 4 in text.md |
| ih | image height of the chief ray, magnitude | 59.75 deg | 0.622 | mm | 0.0124 | printed | data of Example 4 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The value is the distance that is in focus at the
  printed image plane, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
