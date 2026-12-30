# Endoscope objective, 6 elements, 0.725 mm, f/5.191

- lens: US10942348B2/example-2
- source: US10942348B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.725
- f_number: 5.191
- half_field_deg: 69.2
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective from the patent "Endoscope objective optical system" by OLYMPUS CORPORATION.
It has 6 lens elements, one pair of them cemented, and sees 138.4 degrees in water at f/5.191. The
printed field angle and image height follow from a real chief ray, which makes it a good test of
strong distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 12.4 from surface 1, in a medium 1.333.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.76820/71.79 |  |
| 2 | 0.639 | 0.51 | air |  |
| 3 | -3.127 | 0.27 | 2.00330/28.27 |  |
| 4 | infinity | 0.03 | air | stop |
| 5 | infinity | 0.89 | 1.58913/61.14 |  |
| 6 | -0.961 | 0.08 | air |  |
| 7 | infinity | 0.3 | 1.52100/65.13 | plane-parallel plate |
| 8 | infinity | 0.03 | air |  |
| 9 | infinity | 0.51 | 1.88300/40.76 |  |
| 10 | -2.5 | 0.05 | air |  |
| 11 | 2.665 | 0.89 | 1.63854/55.38 |  |
| 12 | -1.817 | 0.3 | 1.95906/17.47 |  |
| 13 | infinity | 0.47 | air |  |
| 14 | infinity | 1.19 | 1.51633/64.14 | plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.725 | mm | 0.0029 | printed | data of Example 2 in text.md |
| ih | image height of the chief ray, magnitude | 69.2 deg | 0.942 | mm | 0.0188 | printed | data of Example 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the text says that image height and field are for observation in water. The object
  distance is not printed. The value is the distance in water (index 1.333, a choice of LensAtlas)
  that is in focus at the printed image plane, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
