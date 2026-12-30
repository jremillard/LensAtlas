# Endoscope objective, 5 elements, 1 mm

- lens: US11487101B2/embodiment-3
- source: US11487101B2
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- half_field_deg: 73.1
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

- Object at a distance of 7.87 from surface 1.
- Stop: surface 5.
- Aperture: 0.320 mm diameter at the stop.
- Half field: 73.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.472 | 1.88300/40.8 |  |
| 2 | 0.775 | 0.464 | air |  |
| 3 | 2.009 | 1.259 | 1.77250/49.6 |  |
| 4 | infinity | 0 | air |  |
| 5 | infinity | 0.024 | air | stop |
| 6 | infinity | 0.394 | 1.54200/63.8 | filter, plane-parallel plate |
| 7 | infinity | 0.614 | 1.77250/49.6 |  |
| 8 | -1.434 | 0.212 | air |  |
| 9 | 2.444 | 1.181 | 1.72916/54.7 |  |
| 10 | -1.093 | 0.551 | 1.84666/23.8 |  |
| 11 | 4.436 | 0.767 | air |  |
| 12 | infinity | 0.315 | 1.52249/59.8 | cover glass of the sensor, plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | data of Embodiment 3 in text.md |
| ih | image height of the chief ray, magnitude | 73.1 deg | 1.07 | mm | 0.0214 | printed | data of Embodiment 3 in text.md |
| magnification | magnification |  | -0.121 |  | 0.00242 | printed | data of Embodiment 3 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The object distance is not printed. 7.87 mm is calculated from the printed magnification; with it
  the paraxial image is 0.047 mm behind the printed image plane, in the cover glass. This is the
  same in all four embodiments.
- Aperture: the patent prints the effective F-number 6.3. The diameter of the stop is calculated
  from it in the paraxial way.
- Field: at 73.1 degrees the chief ray meets the image at 1.053 mm; the patent prints 1.07.
- The table was read by an AI from the text of the patent and traced before it was taken.
