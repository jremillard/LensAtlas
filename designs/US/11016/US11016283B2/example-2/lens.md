# Endoscope objective, 4 elements, 0.686 mm, f/5.233

- lens: US11016283B2/example-2
- source: US11016283B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.686
- f_number: 5.233
- half_field_deg: 60.55
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system, image pickup apparatus, and
endoscope" by OLYMPUS CORPORATION. It has 4 lens elements, one pair of them cemented, and sees 121.1
degrees at f/5.233. The printed field angle and image height follow from a real chief ray, which
makes it a good test of strong distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 16 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.28 | 1.76820/71.79 |  |
| 2 | 0.667 | 0.17 | air |  |
| 3 | infinity | 0.4 | 1.52100/65.13 | plane-parallel plate |
| 4 | infinity | 0.02 | air |  |
| 5 | infinity | 0.03 | air | stop |
| 6 | -3.397 | 0.79 | 1.83480/42.73 |  |
| 7 | -0.746 | 0.08 | air |  |
| 8 | 1.783 | 0.5 | 1.58313/59.38 |  |
| 9 | -0.843 | 0.2 | 1.95906/17.47 |  |
| 10 | -2.744 | 0.43 | air |  |
| 11 | infinity | 0.98 | 1.51633/64.14 | plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.686 | mm | 0.00274 | printed | data of Example 2 in text.md |
| ih | image height of the chief ray, magnitude | 60.55 deg | 0.615 | mm | 0.0123 | printed | data of Example 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The value is the distance that is in focus at the
  printed image plane, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
