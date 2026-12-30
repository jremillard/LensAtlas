# Camera lens, 4 elements, 23.5 mm, f/4

- lens: US3961844A/lens
- source: US3961844A
- example: Tables I and II in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 23.5
- f_number: 4
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: AI

## Description

A simple lens for a small camera by Optigon, from the patent "Lens". Behind the stop stand three
glass lenses, and a fourth lens of plastic sits just in front of the film. It has almost no effect
on the focal length but makes the picture flat, so the camera needs no focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1915 from surface 1.
- Stop: surface 1.
- Aperture: 5.98 mm diameter at the stop.
- Half field: 24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.98 | air | stop |
| 2 | 10.05 | 2.08 | 1.694 / 30.9 | element 1 |
| 3 | -66.137 | 0.23 | air |  |
| 4 | -20.4 | 2 | 1.792 / 25.5 | element 2 |
| 5 | 10.616 | 2.095 | air |  |
| 6 | 27.597 | 2.15 | 1.643 / 59.9 | element 3 |
| 7 | -12.989 | 18.02 | air |  |
| 8 | -13.755 | 1.5 | 1.491 / 58.4 | element 4 |
| 9 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.5 | mm | 0.094 | printed | Tables I and II in text.md |
| bf | paraxial focus from the last surface |  | 1 | mm | 0.35 | printed | Tables I and II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image plane at the printed distance of 1.0 mm is not the focus for an object at infinity (0.71
  mm) but for one 1.9 m or 6.3 feet away. At f/4 the text gives a sharp zone from 4.5 to 10 feet, so
  the lens is set to a distance in the middle of it. The object distance here follows from the
  printed image distance.
- At f/11 the sharp zone is said to be 3 feet to infinity.
- The half field is "of the order of 24 degrees or greater" in the text.
- The flat field lens in front of the film is made of acrylic.
- The table was read by an AI from the text of the patent and traced before it was taken.
