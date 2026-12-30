# Endoscope objective, 6 elements, 0.725 mm, f/5.189

- lens: US10942348B2/example-3
- source: US10942348B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.725
- f_number: 5.189
- half_field_deg: 70.2
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective from the patent "Endoscope objective optical system" by OLYMPUS CORPORATION.
It has 6 lens elements, one pair of them cemented, and sees 140.4 degrees in water at f/5.189. The
printed field angle and image height follow from a real chief ray, which makes it a good test of
strong distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 16.2 from surface 1, in a medium 1.333.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.27 | 1.88300/40.76 |  |
| 2 | 0.703 | 0.51 | air |  |
| 3 | -2.186 | 0.31 | 1.88300/40.76 |  |
| 4 | infinity | 0.03 | air | stop |
| 5 | infinity | 0.69 | 1.56384/60.67 |  |
| 6 | -0.832 | 0.08 | air |  |
| 7 | infinity | 0.3 | 1.52100/65.13 | plane-parallel plate |
| 8 | infinity | 0.03 | air |  |
| 9 | infinity | 0.5 | 1.85026/32.27 |  |
| 10 | -2.194 | 0.05 | air |  |
| 11 | 3.597 | 0.94 | 1.72916/54.68 |  |
| 12 | -1.356 | 0.3 | 1.95906/17.47 |  |
| 13 | infinity | 0.47 | air |  |
| 14 | infinity | 1.19 | 1.51633/64.14 | plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.725 | mm | 0.0029 | printed | data of Example 3 in text.md |
| ih | image height of the chief ray, magnitude | 70.2 deg | 0.942 | mm | 0.0188 | printed | data of Example 3 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the text says that image height and field are for observation in water. The object
  distance is not printed. The value is the distance in water (index 1.333, a choice of LensAtlas)
  that is in focus at the printed image plane, calculated.
- Focal length: the table gives 0.7286 mm and the patent prints 0.725. The indices and radii are as
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
