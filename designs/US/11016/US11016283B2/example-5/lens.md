# Endoscope objective, 4 elements, 0.754 mm, f/5.65

- lens: US11016283B2/example-5
- source: US11016283B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.754
- f_number: 5.65
- half_field_deg: 60.6
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system, image pickup apparatus, and
endoscope" by OLYMPUS CORPORATION. It has 4 lens elements, one pair of them cemented, and sees 121.2
degrees at f/5.65. The printed field angle and image height follow from a real chief ray, which
makes it a good test of strong distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 17.1 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.28 | 1.76820/71.79 |  |
| 2 | 0.687 | 0.44 | air |  |
| 3 | infinity | 0.03 | air | stop |
| 4 | -3.9 | 0.71 | 1.81600/46.62 |  |
| 5 | -0.734 | 0.08 | air |  |
| 6 | 2.5 | 0.63 | 1.62230/53.17 |  |
| 7 | -0.84 | 0.18 | 1.95906/17.47 |  |
| 8 | -2.545 | 0.45 | air |  |
| 9 | infinity | 0.98 | 1.51633/64.14 | plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.754 | mm | 0.00302 | printed | data of Example 5 in text.md |
| ih | image height of the chief ray, magnitude | 60.6 deg | 0.664 | mm | 0.0133 | printed | data of Example 5 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The table prints 0.03 for the space behind surface 5. The printed length from the stop to the last
  lens surface, 1.629, needs 0.08, the value of the other examples, and with it the printed focal
  length and image height fit too. 0.08 is used.
- Object: the patent does not print its distance. The value is the distance that is in focus at the
  printed image plane, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
