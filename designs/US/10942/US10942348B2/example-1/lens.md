# Endoscope objective, 5 elements, 0.703 mm, f/4.996

- lens: US10942348B2/example-1
- source: US10942348B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.703
- f_number: 4.996
- half_field_deg: 69.75
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective from the patent "Endoscope objective optical system" by OLYMPUS CORPORATION.
It has 5 lens elements, one pair of them cemented, and sees 139.5 degrees in water at f/4.996. The
printed field angle and image height follow from a real chief ray, which makes it a good test of
strong distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 20.1 from surface 1, in a medium 1.333.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.76820/71.79 |  |
| 2 | 0.6 | 0.5 | air |  |
| 3 | -5.48 | 0.34 | 2.00330/28.27 |  |
| 4 | infinity | 0.03 | air | stop |
| 5 | infinity | 0.91 | 1.64000/60.08 |  |
| 6 | -0.836 | 0.05 | air |  |
| 7 | infinity | 0.3 | 1.52100/65.13 | plane-parallel plate |
| 8 | infinity | 0.05 | air |  |
| 9 | 2.248 | 1.05 | 1.57099/50.80 |  |
| 10 | -0.97 | 0.3 | 1.95906/17.47 |  |
| 11 | -1.89 | 0.47 | air |  |
| 12 | infinity | 1.19 | 1.51633/64.14 | plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.703 | mm | 0.00281 | printed | data of Example 1 in text.md |
| ih | image height of the chief ray, magnitude | 69.75 deg | 0.942 | mm | 0.0188 | printed | data of Example 1 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the text says that image height and field are for observation in water. The object
  distance is not printed. The value is the distance in water (index 1.333, a choice of LensAtlas)
  that is in focus at the printed image plane, calculated.
- Focal length: the table gives 0.7061 mm and the patent prints 0.703. The indices and radii are as
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
