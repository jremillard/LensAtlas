# Endoscope objective, 4 elements, 0.699 mm, f/5.33

- lens: US11016283B2/example-3
- source: US11016283B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.699
- f_number: 5.33
- half_field_deg: 60.95
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system, image pickup apparatus, and
endoscope" by OLYMPUS CORPORATION. It has 4 lens elements, one pair of them cemented, and sees 121.9
degrees at f/5.33. The printed field angle and image height follow from a real chief ray, which
makes it a good test of strong distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 26.2 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.28 | 1.76820/71.79 |  |
| 2 | 0.667 | 0.17 | air |  |
| 3 | infinity | 0.4 | 1.52100/65.13 | plane-parallel plate |
| 4 | infinity | 0.02 | air |  |
| 5 | infinity | 0.03 | air | stop |
| 6 | -3.142 | 0.73 | 1.77250/49.60 |  |
| 7 | -0.69 | 0.08 | air |  |
| 8 | 1.643 | 0.58 | 1.53775/74.70 |  |
| 9 | -0.943 | 0.21 | 1.95906/17.47 |  |
| 10 | -2.744 | 0.36 | air |  |
| 11 | infinity | 0.98 | 1.51633/64.14 | plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.699 | mm | 0.0028 | printed | data of Example 3 in text.md |
| ih | image height of the chief ray, magnitude | 60.95 deg | 0.625 | mm | 0.0125 | printed | data of Example 3 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The value is the distance that is in focus at the
  printed image plane, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
