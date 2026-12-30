# Endoscope objective, 4 elements, 0.726 mm, f/5.54

- lens: US11016283B2/example-1
- source: US11016283B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.726
- f_number: 5.54
- half_field_deg: 60.95
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system, image pickup apparatus, and
endoscope" by OLYMPUS CORPORATION. It has 4 lens elements, one pair of them cemented, and sees 121.9
degrees at f/5.54. The printed field angle and image height follow from a real chief ray, which
makes it a good test of strong distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 15 from surface 1.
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
| 6 | -3.32 | 0.71 | 1.81600/60.08 |  |
| 7 | -0.729 | 0.08 | air |  |
| 8 | 1.74 | 0.54 | 1.56883/50.80 |  |
| 9 | -0.874 | 0.23 | 1.95906/17.47 |  |
| 10 | -2.744 | 0.44 | air |  |
| 11 | infinity | 0.98 | 1.51633/64.14 | plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.726 | mm | 0.0029 | printed | data of Example 1 in text.md |
| ih | image height of the chief ray, magnitude | 60.95 deg | 0.652 | mm | 0.013 | printed | data of Example 1 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The value is the distance that is in focus at the
  printed image plane, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
