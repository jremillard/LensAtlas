# Endoscope objective, 5 elements, 1 mm

- lens: US11487101B2/embodiment-4
- source: US11487101B2
- example: Embodiment 4, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- half_field_deg: 72.2
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective from the patent "Endoscope objective lens unit and endoscope" by HOYA
CORPORATION. It has 5 lens elements. A small wide lens for the tip of an endoscope. All lengths are
in units of the focal length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 7.88 from surface 1.
- Stop: surface 5.
- Aperture: 0.322 mm diameter at the stop.
- Half field: 72.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.472 | 1.88300/40.8 |  |
| 2 | 0.784 | 0.456 | air |  |
| 3 | 2.014 | 1.258 | 1.77250/49.6 |  |
| 4 | infinity | 0 | air |  |
| 5 | infinity | 0.024 | air | stop |
| 6 | infinity | 0.998 | 1.77250/49.6 |  |
| 7 | -1.37 | 0.157 | air |  |
| 8 | 2.425 | 0.975 | 1.72916/54.7 |  |
| 9 | -1.045 | 0.55 | 1.84666/23.8 |  |
| 10 | 4.48 | 0.079 | air |  |
| 11 | infinity | 0.393 | 1.54200/63.8 | filter, plane-parallel plate |
| 12 | infinity | 0.549 | air |  |
| 13 | infinity | 0.314 | 1.52249/59.8 | cover glass of the sensor, plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | data of Embodiment 4 in text.md |
| ih | image height of the chief ray, magnitude | 72.2 deg | 1.07 | mm | 0.0214 | printed | data of Embodiment 4 in text.md |
| magnification | magnification |  | -0.121 |  | 0.00242 | printed | data of Embodiment 4 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The object distance is not printed. 7.88 mm is calculated from the printed magnification; with it
  the paraxial image is 0.048 mm behind the printed image plane, in the cover glass. This is the
  same in all four embodiments.
- Aperture: the patent prints the effective F-number 6.2. The diameter of the stop is calculated
  from it in the paraxial way.
- Field: at 72.2 degrees the chief ray meets the image at 1.051 mm; the patent prints 1.07.
- The table was read by an AI from the text of the patent and traced before it was taken.
