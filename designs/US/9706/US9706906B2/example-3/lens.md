# Stereo endoscope objective, 9 elements, f/3.5

- lens: US9706906B2/example-3
- source: US9706906B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 3.5
- half_field_deg: 23.5
- wavelength_um: 0.5461
- reading: AI

## Description

A stereo endoscope objective by Olympus from the patent "Endoscope objective optical system". It has
9 elements with spherical surfaces only. Two such pictures side by side make a stereo view.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- A coordinate break moves the axes for everything after it by the decenters.
- Index is at the e line (546.1 nm), Abbe number at the d line.

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 13.
- Entrance pupil diameter 0.1416.
- Half field: 23.5 degrees.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -12.5697 | 0.6 | 1.883 / 40.7645 |  |
| 2 | sphere | 3.12377 | 1.04167 | air |  |
| 3 | sphere | -15.47 | 1.36097 | 1.92286 / 18.8966 |  |
| 4 | sphere | -3.84137 | 0.801512 | air |  |
| 5 | sphere | -4.20218 | 1.36097 | 1.63854 / 55.3792 |  |
| 6 | sphere | 2.89504 | 1.00414 | air |  |
| 7 | sphere | -19.4523 | 1.33611 | 1.84666 / 23.7775 |  |
| 8 | sphere | 4.08815 | 1.78599 | 1.7495 / 35.3319 |  |
| 9 | sphere | -11.1098 | 0.1 | air |  |
| 10 | sphere | -14.0755 | 1.6083 | 1.603 / 65.4427 |  |
| 11 | sphere | -3.71871 | 0.12 | air |  |
| 12 | coordinate break |  | 0 |  | to the axis of one of the two rear groups |
| 13 | sphere | infinity | 0.1 | air | stop |
| 14 | sphere | -1.00081 | 0.35 | 1.78472 / 25.683 |  |
| 15 | sphere | -1.19388 | 0.17 | air |  |
| 16 | sphere | 1.59833 | 0.4 | 1.92286 / 18.8966 |  |
| 17 | sphere | 1.05853 | 0.05 | air |  |
| 18 | sphere | 1.22734 | 1.08349 | 1.51633 / 64.1411 |  |
| 19 | sphere | -2.30257 | 0.965003 | air |  |
| 20 | sphere | infinity | 0.45 | 1.51633 / 64.1411 | prism |
| 21 | sphere | infinity | 0.9 | 1.51633 / 64.1411 | reflecting surface of the prism, drawn straight |
| 22 | sphere | infinity | 0.4 | 1.51633 / 64.1411 | reflecting surface of the prism, drawn straight |
| 23 | sphere | infinity | 0.3 | 1.51633 / 64.1411 | prism |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 12 | 0 | 1.3 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface, object at the printed distance |  | 0.3 | mm | 0.015 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective is a stereo pair: behind the common front (elements 1 to 6) stand two equal rear
  groups side by side, each with its own stop and picture. The table gives one of them; its axis is
  1.3 mm beside the axis of the front (values printed below the table in text.md).
- A prism with two reflecting surfaces (surfaces 21 and 22 of the table here) brings the two
  pictures closer together. The patent gives no angles, so the light path is drawn straight, as in
  the table.
- The table prints no index for the last 0.3 mm in front of the image. With air there the picture
  would fall 0.1 mm before the image surface in examples 3 and 4; with the glass of the prism (a
  cover glass on the camera chip) it falls on it within 0.01 mm. So the glass is used here.
- The printed angle of view is 47 degrees. The table gives a picture height of 0.18 mm for it; the
  printed picture height of 0.3 mm belongs to about 65 degrees.
- The focal length of 0.4955 mm follows from the table; the patent does not print it.
- The entrance pupil is the focal length that follows from the table, 0.4955 mm, divided by the
  printed F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
