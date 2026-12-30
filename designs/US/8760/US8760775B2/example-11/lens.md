# Miniature camera lens, 5 elements, 3.72 mm, f/2.79

- lens: US8760775B2/example-11
- source: US8760775B2
- example: Example 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.72
- f_number: 2.79
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.72 mm
at f/2.79.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.79 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image: surface 13, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2079 | 0.4195 | 1.533914 / 55.89 | element 1, asphere |
| 2 | -205.2238 | 0.1 | air | asphere |
| 3 | -2.5300 | 0.3499 | 1.633506 / 23.63 | element 2, asphere |
| 4 | 146.5792 | 0.1291 | air | asphere |
| 5 | 2.9486 | 0.3998 | 1.533914 / 55.89 | element 3, asphere |
| 6 | 9.1632 | 0.6884 | air | asphere |
| 7 | 6.0401 | 0.4999 | 1.533914 / 55.89 | element 4, asphere |
| 8 | 0.9589 | 0.0999 | air | asphere |
| 9 | 1.0794 | 0.3998 | 1.533914 / 55.89 | element 5, asphere |
| 10 | 1.5411 | 0.4 | air | asphere |
| 11 | infinity | 0.1 | 1.516330 / 64.14 | filter or cover glass |
| 12 | infinity | 0.286394 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -15.63885 | -1.571795E-01 | 2.229746E+00 | -2.367106E+00 | -2.047251E+01 | 1.048437E+02 | -2.192118E+02 | 2.025451E+02 | -6.942787E+01 | 8.389134E+01 | -3.991605E+01 | -2.542067E+02 | -8.712927E+00 | 6.407738E+02 | -4.374259E+02 |
| 2 | -101 | -7.850574E-02 | 3.190489E-01 | -1.267273E-01 | -1.295154E+01 | 6.801582E+01 | -1.519093E+02 | 1.516062E+02 | -7.29338E+01 | 1.841524E+02 | -4.959179E+02 | 6.569947E+02 | -6.516114E+02 | 5.319677E+02 | -2.126815E+02 |
| 3 | -93.92256 | 1.816737E-01 | -1.947707E+00 | 3.331859E+00 | 7.867763E+00 | -3.70193E+01 | 5.134192E+01 | -2.747003E+01 | 3.093389E+01 | -5.849588E+01 | -1.889948E+01 | 8.749518E+01 | 3.770174E+01 | -1.322544E+02 | 5.697091E+01 |
| 4 | -101 | 4.308325E-02 | -5.042551E-01 | 9.355293E-01 | 1.678187E+00 | -5.12262E+00 | 3.836224E+00 | 7.695644E+00 | -2.168611E+01 | 1.403785E+01 | 1.97902E+01 | -4.147564E+01 | 4.165118E+01 | -3.467111E+01 | 1.376523E+01 |
| 5 | -101 | -8.265094E-02 | 6.037482E-01 | -3.833091E+00 | 9.562601E+00 | -9.901735E+00 | -1.066193E+01 | 5.614411E+01 | -8.471261E+01 | 6.188279E+01 | -5.186951E+01 | 8.278482E+01 | -5.127923E+01 | -1.765214E+01 | 1.910882E+01 |
| 6 | 10.40381 | 2.392398E-03 | -3.487196E-01 | 1.759578E-01 | -1.332396E+00 | 4.730914E+00 | -3.348577E+00 | -1.054603E+01 | 1.964807E+01 | -3.175571E-01 | -2.626537E+01 | 3.351179E+01 | -3.370855E+01 | 2.708468E+01 | -9.256046E+00 |
| 7 | -25.54887 | -1.602442E-01 | 2.938048E-01 | -2.1282E+00 | 1.922885E-01 | 1.498302E+01 | -3.464697E+01 | 2.350946E+01 | 7.69462E+00 | -1.665224E+00 | -3.530232E+01 | 4.795516E+01 | -3.590393E+01 | 1.955421E+01 | -5.262806E+00 |
| 8 | -11.08568 | -4.494693E-01 | 7.692473E-02 | -1.034737E-01 | 6.904038E-02 | -3.022171E-01 | 4.677113E-01 | -4.029204E-02 | -2.982957E-01 | 1.030203E-01 | 1.14588E-01 | -5.028235E-02 | -2.984062E-02 | 1.868935E-02 | -2.246168E-03 |
| 9 | -16.91019 | -9.865774E-02 | -1.261542E+00 | 1.430241E-01 | 2.135406E+00 | -6.472551E-01 | -1.337207E+00 | 4.11329E-01 | 5.809389E-01 | -1.7092E-01 | -2.161681E-01 | 1.279318E-01 | -1.256136E-02 | -5.410106E-03 | 1.054335E-03 |
| 10 | -5.286904 | 7.31708E-02 | -1.470577E+00 | 1.190541E+00 | 1.783061E+00 | -3.202818E+00 | 1.694272E+00 | -2.540488E-01 | -1.035656E-02 | 5.728781E-03 | -3.740086E-02 | 1.746853E-02 | 4.839641E-03 | -4.186958E-03 | 6.562776E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.72 | mm | 0.0149 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.7144 for the last distance. There the rays do not meet: they come together
  0.2864 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
