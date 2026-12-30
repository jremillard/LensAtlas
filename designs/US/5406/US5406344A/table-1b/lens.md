# Camera lens, 1 elements, 100 mm, f/11

- lens: US5406344A/table-1b
- source: US5406344A
- example: TABLE 1(b) in text.md
- type: camera lens
- elements: 1
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 11
- half_field_deg: 6.16
- wavelength_um: 0.5876
- reading: AI

## Description

A single lens of elastic material by Olympus, for a simple camera with a stop in front of the lens.
The camera changes the two radii of the lens when only the middle of the picture is used. This is
the shape for the middle of the picture. The focal length is 100 mm at f/11.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 30 | air | stop |
| 2 | 90.91 | 5 | 1.51633 | element 1 |
| 3 | -117.27 | 98.1 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE 1(b) in text.md |
| bf | paraxial focus from the last surface |  | 98.1 | mm | 2.5 | printed | TABLE 1(b) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An elastic lens whose shape the camera changes. This is its shape for a trimming magnification of
  2.
- The largest image height is 10.8 mm. The half field is calculated from it and the focal length.
- The Abbe number is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
